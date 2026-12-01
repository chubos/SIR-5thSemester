#!/usr/bin/env python3
"""Raport rozkladu confidence + HITL (evidence do weryfikacji)."""

from __future__ import annotations

import json
import sqlite3
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / ".pydeps"))
sys.path.insert(0, str(ROOT))

from czyszczenie.paths import CORRECTED_DIR, DB_PATH, METRICS_DIR, REPORT_PATH


def _bucket(c: float) -> str:
    if c >= 0.75:
        return "pewne"
    if c >= 0.45:
        return "umiarkowane"
    return "niepewne"


def build_report() -> str:
    lines = []
    lines.append("# Raport jakosci bazy kandydatow (instrukcja 3, ocena 5.0)\n")
    lines.append("## Notatka metodyczna\n")
    lines.append(
        "Ekstrakcje LLM wykonal **agent Cursor (model wbudowany)**, bez lokalnego Ollama/"
        "Qwen - ze wzgledu na ograniczenia sprzetowe. Parsing PDF: pdfplumber z podzialem "
        "kolumn (sidebar/main). Korekcja: rapidfuzz + slownik wzorcowy + reguly konfliktow "
        "CV vs opinia. Baza: SQLite.\n"
    )

    confs = []
    hitl = []
    flags = []
    for path in sorted(CORRECTED_DIR.glob("*.json")):
        if path.name.startswith("_"):
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        cid = data["id_kandydata"]
        for fl in data.get("flagi_niespojnosci") or []:
            flags.append((cid, fl))
        # gather evidence fields from nested dump
        def walk(obj, prefix=""):
            if isinstance(obj, dict):
                if set(obj.keys()) >= {"value", "confidence", "evidence"}:
                    if obj.get("value") is None:
                        return
                    confs.append(float(obj.get("confidence") or 0))
                    c = float(obj.get("confidence") or 0)
                    if c < 0.45 and obj.get("value") is not None:
                        hitl.append(
                            {
                                "id": cid,
                                "path": prefix,
                                "value": obj.get("value"),
                                "confidence": c,
                                "evidence": obj.get("evidence") or "",
                            }
                        )
                    if obj.get("value") is not None and (
                        not obj.get("evidence") or len(str(obj.get("evidence"))) < 12
                    ):
                        hitl.append(
                            {
                                "id": cid,
                                "path": prefix,
                                "value": obj.get("value"),
                                "confidence": c,
                                "evidence": obj.get("evidence") or "(brak cytatu)",
                                "powod": "slabe_evidence",
                            }
                        )
                    return
                for k, v in obj.items():
                    walk(v, f"{prefix}.{k}" if prefix else k)
            elif isinstance(obj, list):
                for i, v in enumerate(obj):
                    walk(v, f"{prefix}[{i}]")

        walk(data)

    buckets = Counter(_bucket(c) for c in confs)
    total = max(len(confs), 1)
    lines.append("## Rozklad confidence\n")
    lines.append(f"- Liczba pol z trojka evidence: **{len(confs)}**")
    for name in ("pewne", "umiarkowane", "niepewne"):
        n = buckets.get(name, 0)
        lines.append(f"- {name}: **{n}** ({100 * n / total:.1f}%)")
    lines.append("")

    lines.append("## Flagi niespojnosci (konflikty CV vs opinie)\n")
    lines.append(f"Lacznie flag: **{len(flags)}**\n")
    for cid, fl in flags[:40]:
        lines.append(
            f"- `{cid}` / `{fl.get('cecha')}`: {fl.get('opis')} "
            f"(severity={fl.get('severity')})"
        )
    if len(flags) > 40:
        lines.append(f"- - oraz {len(flags) - 40} kolejnych")
    lines.append("")

    # dedupe hitl
    seen = set()
    uniq_hitl = []
    for h in hitl:
        key = (h["id"], h["path"], str(h.get("value")))
        if key in seen:
            continue
        seen.add(key)
        uniq_hitl.append(h)

    lines.append("## Human-in-the-Loop - rekordy do weryfikacji\n")
    lines.append(
        "Cechy z niska pewnoscia, slabym cytatem lub po konflikcie. "
        "Ponizej evidence zrodlowe.\n"
    )
    for h in uniq_hitl[:60]:
        ev = (h.get("evidence") or "").replace("\n", " ")
        lines.append(
            f"- **{h['id']}** `{h['path']}` = `{h['value']}` "
            f"(conf={h['confidence']:.2f})\n  - evidence: _{ev[:180]}_"
        )
    lines.append("")

    metrics_path = METRICS_DIR / "before_after.json"
    if metrics_path.exists():
        metrics = json.loads(metrics_path.read_text(encoding="utf-8"))
        lines.append("## Metryki przed / po czyszczeniu\n")
        # averages
        keys = ["kompletnosc", "poprawnosc_formatu", "spojnosc"]
        for stage in ("przed", "po"):
            vals = {k: [] for k in keys}
            for m in metrics.values():
                for k in keys:
                    vals[k].append(m[stage][k])
            avg = {k: sum(vals[k]) / max(len(vals[k]), 1) for k in keys}
            lines.append(
                f"- **{stage}**: kompletnosc={avg['kompletnosc']:.3f}, "
                f"format={avg['poprawnosc_formatu']:.3f}, spojnosc={avg['spojnosc']:.3f}"
            )
        lines.append("")

    if DB_PATH.exists():
        conn = sqlite3.connect(DB_PATH)
        lines.append("## Stan bazy SQLite\n")
        for table in ("kandydaci", "cechy", "opinie", "flagi_niespojnosci", "metryki_naprawy"):
            n = conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
            lines.append(f"- `{table}`: {n}")
        conn.close()
        lines.append("")

    lines.append("## Pliki wynikowe\n")
    lines.append("- `data/raw/` - tekst + layout z PDF")
    lines.append("- `data/extracted/` - drafty po ekstrakcji agenta")
    lines.append("- `data/corrected/` - po fuzzy + konfliktach")
    lines.append("- `kandydaci.db` - baza relacyjna")
    lines.append("- `data/metrics/before_after.json` - metryki per kandydat\n")
    return "\n".join(lines)


def main():
    report = build_report()
    REPORT_PATH.write_text(report, encoding="utf-8")
    print(f"wrote {REPORT_PATH} ({len(report)} chars)")


if __name__ == "__main__":
    main()
