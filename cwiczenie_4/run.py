#!/usr/bin/env python3
"""Cwiczenie 4: baza SQLite -> embeddingi -> LGBMRanker -> zespol 6 osob."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / ".pydeps"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from api import RecommendationAPI

OUT = Path(__file__).resolve().parent / "wyniki_rekomendacji.json"


def main():
    print("1) odczyt SQLite + embeddingi + ranking")
    api = RecommendationAPI(rebuild=True)
    print(f"  kandydatow: {len(api.candidates)}")
    print("2) API JSON: ranking, zespol, SHAP")
    payload = api.run()
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print("zapisano", OUT)
    print(json.dumps({
        "team_score": payload["team"]["total_score"],
        "team": [
            {"role": m["assigned_role"], "id": m["id"], "name": f"{m['imie']} {m['nazwisko']}", "score": m["score"]}
            for m in payload["team"]["team"]
        ],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
