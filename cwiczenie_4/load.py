"""Odczyt kandydatow z bazy cwiczenia 3. Brak wartosci = 0, bez srednich."""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB_CANDIDATES = [
    HERE.parent / "cwiczenie_3" / "kandydaci.db",
]


def db_path() -> Path:
    for p in DB_CANDIDATES:
        if p.exists():
            return p
    raise FileNotFoundError("Brak kandydaci.db - najpierw uruchom cwiczenie_3/run.py")


def load_candidates() -> list[dict]:
    conn = sqlite3.connect(db_path())
    conn.row_factory = sqlite3.Row
    tables = {r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    flag_table = "flagi" if "flagi" in tables else "flagi_niespojnosci"
    role_col = "rola" if "rola" in [c[1] for c in conn.execute("PRAGMA table_info(kandydaci)")] else "aplikowana_rola"
    real_col = "profil_realny" if "profil_realny" in [c[1] for c in conn.execute("PRAGMA table_info(kandydaci)")] else "realny_profil_zawodowy"
    sent_col = "sentiment" if "sentiment" in [c[1] for c in conn.execute("PRAGMA table_info(opinie)")] else "sentiment_score"

    out = []
    for row in conn.execute("SELECT * FROM kandydaci ORDER BY id"):
        cid = row["id"]
        cechy = []
        for fr in conn.execute(
            "SELECT sciezka, kategoria, value_json, confidence, evidence FROM cechy WHERE kandydat_id=?",
            (cid,),
        ):
            try:
                val = json.loads(fr["value_json"])
            except Exception:
                val = None
            cechy.append({
                "path": fr["sciezka"],
                "name": fr["sciezka"].split(".")[-1],
                "kat": fr["kategoria"],
                "value": val,
                "confidence": float(fr["confidence"] or 0),
                "evidence": fr["evidence"] or "",
            })
        opinie = [
            {
                "kind": op["kind"],
                "sentiment": float(op[sent_col] or 0),
                "claims": json.loads(op["claims_json"] or "[]"),
                "evidence": op["evidence"] or "",
            }
            for op in conn.execute("SELECT * FROM opinie WHERE kandydat_id=?", (cid,))
        ]
        flagi = [dict(fr) for fr in conn.execute(f"SELECT * FROM {flag_table} WHERE kandydat_id=?", (cid,))]
        by_name = {c["name"]: c for c in cechy}
        out.append({
            "id": cid,
            "rola": row[role_col],
            "profil_realny": row[real_col],
            "imie": row["imie"],
            "nazwisko": row["nazwisko"],
            "cechy": cechy,
            "by_name": by_name,
            "opinie": opinie,
            "flagi": flagi,
        })
    conn.close()
    return out


def get(cand: dict, name: str, default=None):
    rec = cand["by_name"].get(name)
    if not rec or rec["value"] is None:
        return default
    return rec["value"]
