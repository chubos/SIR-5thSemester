#!/usr/bin/env python3
"""Hybrydowa korekcja fuzzy + reguly konfliktow CV vs opinie."""

from __future__ import annotations

import json
import re
import sys
from copy import deepcopy
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / ".pydeps"))
sys.path.insert(0, str(ROOT))

from rapidfuzz import fuzz, process

from czyszczenie.dictionary import CANONICAL_TERMS, EXPLICIT_MAP
from czyszczenie.models import (
    FlagaNiespojnosci,
    OpinionKind,
    ProfilKandydataExtracted,
    walk_evidence_fields,
)
from czyszczenie.paths import CORRECTED_DIR, EXTRACTED_DIR, METRICS_DIR

FUZZY_THRESHOLD = 80


def _normalize_phone(value: str | None) -> str | None:
    if not value:
        return None
    digits = re.sub(r"\D", "", value)
    if len(digits) == 9:
        return "+48" + digits
    if len(digits) == 11 and digits.startswith("48"):
        return "+" + digits
    if value.startswith("+") and digits:
        return "+" + digits
    return value


def _correct_term(token: str) -> tuple[str, float, str]:
    if token in EXPLICIT_MAP:
        return EXPLICIT_MAP[token], 0.95, "explicit_map"
    if token.lower() in {k.lower(): k for k in EXPLICIT_MAP}:
        for k, v in EXPLICIT_MAP.items():
            if k.lower() == token.lower():
                return v, 0.95, "explicit_map"
    match = process.extractOne(
        token,
        CANONICAL_TERMS,
        scorer=fuzz.WRatio,
    )
    if match and match[1] >= FUZZY_THRESHOLD:
        return match[0], match[1] / 100.0, "fuzzy"
    return token, 0.0, "none"


def correct_raw_mentions(profile: dict) -> list[dict]:
    corrections = []
    mentions = list(profile.get("raw_tech_mentions") or [])
    cleaned = []
    for m in mentions:
        new, score, how = _correct_term(str(m))
        if how != "none" and new != m:
            corrections.append(
                {"from": m, "to": new, "score": round(score, 3), "method": how}
            )
            cleaned.append(new)
        else:
            cleaned.append(m)
    # unique preserve order
    seen = set()
    uniq = []
    for x in cleaned:
        if x not in seen:
            seen.add(x)
            uniq.append(x)
    profile["raw_tech_mentions"] = uniq
    profile.setdefault("meta", {})["tech_corrections"] = corrections
    return corrections


def _find_snippet(blob: str, *needles: str) -> str:
    low = blob.lower()
    for n in needles:
        i = low.find(n.lower())
        if i >= 0:
            start = max(0, i - 40)
            end = min(len(blob), i + len(n) + 60)
            return re.sub(r"\s+", " ", blob[start:end]).strip()
    return ""


def apply_conflict_rules(profile: dict) -> list[dict]:
    flags = []
    opinions = profile.get("opinie") or []
    neg_text = " ".join(
        (o.get("evidence") or "") + " " + " ".join(o.get("claims") or [])
        for o in opinions
        if o.get("kind") == "negative"
    ).lower()

    def add(cecha, opis, cv_value, claim, severity=0.8):
        flags.append(
            {
                "cecha": cecha,
                "opis": opis,
                "cv_value": cv_value,
                "opinion_claim": claim,
                "severity": severity,
            }
        )

    tech = profile.get("kat3_techniczne", {})
    cpp = (((tech.get("programowanie") or {}).get("znajomosc_cpp") or {}).get("value"))
    if cpp is not None and int(cpp) >= 4:
        if any(
            x in neg_text
            for x in [
                "nie zna podstaw",
                "nie zna c",
                "podstaw c plus",
                "blizszy 2",
                "blizszy 2",
                "poziom pythona bli?",
            ]
        ):
            add(
                "znajomosc_cpp",
                "CV deklaruje wysoki poziom, opinia negatywna podwaza kompetencje jezykowe",
                cpp,
                "opinia negatywna o podstawach/jezyku",
            )
            ev = tech["programowanie"]["znajomosc_cpp"]
            ev["confidence"] = min(float(ev.get("confidence") or 1), 0.35)

    py = (((tech.get("programowanie") or {}).get("znajomosc_python") or {}).get("value"))
    if py is not None and int(py) >= 4 and (
        "poziom pythona" in neg_text or "python" in neg_text and "2 ni? 5" in neg_text
    ):
        add("znajomosc_python", "Konflikt poziomu Pythona CV vs opinia", py, "opinia o poziomie Pythona")
        ev = tech["programowanie"]["znajomosc_python"]
        ev["confidence"] = min(float(ev.get("confidence") or 1), 0.35)

    iso = (
        ((profile.get("kat2_wyksztalcenie") or {}).get("uprawnienia") or {})
        .get("certyfikat_iso26262")
        or {}
    )
    if iso.get("value") is True and (
        "nie posiada certyfikatu iso" in neg_text
        or "nie ma certyfikatu iso" in neg_text
        or "certyfikat scrum wygas" in neg_text
    ):
        if "iso" in neg_text:
            add("certyfikat_iso26262", "CV: certyfikat tak, opinia zaprzecza", True, "brak certyfikatu")
            iso["confidence"] = min(float(iso.get("confidence") or 1), 0.3)

    # generic: contradictions listed on opinions
    for op in opinions:
        for c in op.get("contradictions_vs_cv") or []:
            add("contradiction", c, None, c, severity=0.7)

    # lower confidence when evidence empty
    model = ProfilKandydataExtracted.model_validate(profile)
    for path, ev in walk_evidence_fields(model):
        if ev.value is not None and (not ev.evidence or len(ev.evidence) < 8):
            # mutate via path on profile dict
            _set_confidence_by_path(profile, path, min(ev.confidence, 0.45))

    # fuzzy corrections lower confidence on related skill text fields in meta only
    for corr in profile.get("meta", {}).get("tech_corrections") or []:
        if corr.get("method") == "fuzzy" and corr.get("score", 1) < 0.9:
            profile.setdefault("meta", {}).setdefault("confidence_penalties", []).append(
                {"reason": f"silna korekcja fuzzy {corr['from']}->{corr['to']}", "factor": 0.7}
            )

    profile["flagi_niespojnosci"] = flags
    return flags


def _set_confidence_by_path(profile: dict, path: str, conf: float) -> None:
    parts = path.replace("[", ".").replace("]", "").split(".")
    cur: Any = profile
    for p in parts[:-1]:
        if isinstance(cur, list):
            cur = cur[int(p)]
        else:
            cur = cur.get(p)
            if cur is None:
                return
    last = parts[-1]
    if isinstance(cur, dict) and last in cur and isinstance(cur[last], dict):
        if "confidence" in cur[last]:
            cur[last]["confidence"] = conf


def normalize_formats(profile: dict) -> None:
    pers = profile.get("kat1_podstawowe", {}).get("personalne", {})
    if pers.get("email"):
        pers["email"] = pers["email"].strip().lower()
    if pers.get("telefon"):
        pers["telefon"] = _normalize_phone(pers["telefon"])
    if pers.get("imie"):
        pers["imie"] = pers["imie"].strip().title()
    if pers.get("nazwisko"):
        pers["nazwisko"] = pers["nazwisko"].strip().title()


def process_one(raw: dict) -> dict:
    profile = deepcopy(raw)
    normalize_formats(profile)
    corrections = correct_raw_mentions(profile)
    # downgrade confidence for skills if fuzzy hit related tokens in evidence
    for path, ev in walk_evidence_fields(ProfilKandydataExtracted.model_validate(profile)):
        evidence = (ev.evidence or "").lower()
        for corr in corrections:
            if corr["from"].lower() in evidence and corr["method"] in ("fuzzy", "explicit_map"):
                _set_confidence_by_path(
                    profile,
                    path,
                    min(float(getattr(ev, "confidence", 1) or 1) * 0.7, 0.6),
                )
    flags = apply_conflict_rules(profile)
    profile.setdefault("meta", {})["n_corrections"] = len(corrections)
    profile.setdefault("meta", {})["n_flags"] = len(flags)
    # final validate
    model = ProfilKandydataExtracted.model_validate(profile)
    return model.model_dump(mode="json")


def metrics_before_after(before: dict, after: dict) -> dict:
    def completeness(p: dict) -> float:
        vals = []
        for _, ev in walk_evidence_fields(ProfilKandydataExtracted.model_validate(p)):
            vals.append(1.0 if ev.value is not None else 0.0)
        return sum(vals) / max(len(vals), 1)

    def format_ok(p: dict) -> float:
        try:
            ProfilKandydataExtracted.model_validate(p)
            return 1.0
        except Exception:
            return 0.0

    def consistency(p: dict) -> float:
        n = len(p.get("flagi_niespojnosci") or [])
        return max(0.0, 1.0 - 0.15 * n)

    return {
        "przed": {
            "kompletnosc": round(completeness(before), 3),
            "poprawnosc_formatu": format_ok(before),
            "spojnosc": round(consistency(before), 3),
        },
        "po": {
            "kompletnosc": round(completeness(after), 3),
            "poprawnosc_formatu": format_ok(after),
            "spojnosc": round(consistency(after), 3),
        },
    }


def process_all() -> dict:
    CORRECTED_DIR.mkdir(parents=True, exist_ok=True)
    METRICS_DIR.mkdir(parents=True, exist_ok=True)
    files = sorted(EXTRACTED_DIR.glob("*.json"))
    summary = {"processed": 0, "errors": []}
    all_metrics = {}
    for path in files:
        if path.name.startswith("_"):
            continue
        before = json.loads(path.read_text(encoding="utf-8"))
        try:
            after = process_one(before)
        except Exception as exc:  # noqa: BLE001
            summary["errors"].append(f"{path.name}: {exc}")
            continue
        cid = after["id_kandydata"]
        (CORRECTED_DIR / f"{cid}.json").write_text(
            json.dumps(after, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        all_metrics[cid] = metrics_before_after(before, after)
        summary["processed"] += 1
        print(cid, "flags", after.get("meta", {}).get("n_flags"), "corr", after.get("meta", {}).get("n_corrections"))
    (METRICS_DIR / "before_after.json").write_text(
        json.dumps(all_metrics, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (CORRECTED_DIR / "_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return summary


def main():
    print(json.dumps(process_all(), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
