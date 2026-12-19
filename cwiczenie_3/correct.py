"""Korekcja literowek (slownik + rapidfuzz) i konflikty CV vs opinia."""

from __future__ import annotations

import json
import sys
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / ".pydeps"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from rapidfuzz import fuzz, process

from models import Profil, walk_cechy

EXTRACTED = Path(__file__).resolve().parent / "data" / "extracted"
CORRECTED = Path(__file__).resolve().parent / "data" / "corrected"

CANON = ["ROS 2", "Python", "Linux", "Cartographer", "SolidWorks", "Altium", "Gazebo", "C++", "C++17", "Nav2", "STM32", "CAN-FD"]
MAP = {
    "Pytom": "Python", "RROS2": "ROS 2", "Linuxx": "Linux", "Cartografer": "Cartographer",
    "SolidWorkz": "SolidWorks", "Alitum": "Altium", "Gazeboo": "Gazebo",
    "CPP": "C++", "C plus plus": "C++", "IsaacSIm": "Isaac Sim", "Nav22": "Nav2",
}


def popraw_termin(token: str) -> tuple[str, str]:
    if token in MAP:
        return MAP[token], "slownik"
    hit = process.extractOne(token, CANON, scorer=fuzz.WRatio)
    if hit and hit[1] >= 80:
        return hit[0], "fuzzy"
    return token, "bez_zmian"


def koryguj(profile: dict) -> dict:
    p = deepcopy(profile)
    mentions, poprawki = [], []
    for m in p.get("raw_tech_mentions") or []:
        nowy, jak = popraw_termin(str(m))
        if nowy != m:
            poprawki.append({"z": m, "na": nowy, "metoda": jak})
        mentions.append(nowy)
    p["raw_tech_mentions"] = list(dict.fromkeys(mentions))
    p.setdefault("meta", {})["poprawki"] = poprawki

    # telefon
    tel = p["kat1"].get("telefon")
    if tel:
        digits = "".join(ch for ch in tel if ch.isdigit())
        if len(digits) == 9:
            p["kat1"]["telefon"] = "+48" + digits
        elif digits.startswith("48") and len(digits) == 11:
            p["kat1"]["telefon"] = "+" + digits
    if p["kat1"].get("email"):
        p["kat1"]["email"] = p["kat1"]["email"].strip().lower()

    # kara confidence po fuzzy
    if any(x["metoda"] == "fuzzy" for x in poprawki):
        for name in ("znajomosc_cpp", "znajomosc_python", "framework_ros2"):
            ev = p["kat3"][name]
            if ev.get("value") is not None:
                ev["confidence"] = min(float(ev.get("confidence") or 1) * 0.7, 0.6)

    # konflikt CV vs opinia negatywna
    flags = []
    neg = " ".join(
        (o.get("evidence") or "") + " " + " ".join(o.get("claims") or [])
        for o in p.get("opinie") or []
        if o.get("kind") == "negative"
    ).lower()
    cpp = p["kat3"]["znajomosc_cpp"].get("value")
    if cpp is not None and int(cpp) >= 4 and "nie zna podstaw" in neg:
        flags.append({
            "cecha": "znajomosc_cpp",
            "opis": "CV: wysoki C++, opinia: nie zna podstaw",
            "cv_value": cpp,
            "opinion_claim": "nie zna podstaw",
            "severity": 0.8,
        })
        p["kat3"]["znajomosc_cpp"]["confidence"] = min(float(p["kat3"]["znajomosc_cpp"].get("confidence") or 1), 0.35)
    for op in p.get("opinie") or []:
        for c in op.get("contradictions_vs_cv") or []:
            flags.append({"cecha": "contradiction", "opis": c, "severity": 0.7})

    # slabe evidence -> nizszy confidence
    model = Profil.model_validate(p)
    for path, ev in walk_cechy(model):
        if ev.value is not None and len(ev.evidence or "") < 8:
            parts = path.split(".")
            cur = p
            for part in parts[:-1]:
                cur = cur[part]
            if isinstance(cur.get(parts[-1]), dict):
                cur[parts[-1]]["confidence"] = min(float(cur[parts[-1]].get("confidence") or 0), 0.45)

    p["flagi"] = flags
    p["meta"]["n_poprawek"] = len(poprawki)
    p["meta"]["n_flag"] = len(flags)
    return Profil.model_validate(p).model_dump(mode="json")


def correct_all() -> dict:
    CORRECTED.mkdir(parents=True, exist_ok=True)
    n = 0
    for path in sorted(EXTRACTED.glob("*.json")):
        after = koryguj(json.loads(path.read_text(encoding="utf-8")))
        (CORRECTED / path.name).write_text(json.dumps(after, ensure_ascii=False, indent=2), encoding="utf-8")
        n += 1
    print(f"korekcja: {n} profili")
    return {"poprawione": n}
