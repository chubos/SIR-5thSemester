"""Zapis oczyszczonych profili do SQLite."""

from __future__ import annotations

import json
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / ".pydeps"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from models import Profil, walk_cechy

CORRECTED = Path(__file__).resolve().parent / "data" / "corrected"
DB_PATH = Path(__file__).resolve().parent / "kandydaci.db"

SCHEMA = """
DROP TABLE IF EXISTS flagi;
DROP TABLE IF EXISTS opinie;
DROP TABLE IF EXISTS cechy;
DROP TABLE IF EXISTS kandydaci;
CREATE TABLE kandydaci (
    id TEXT PRIMARY KEY, rola TEXT, profil_realny TEXT,
    imie TEXT, nazwisko TEXT, email TEXT, telefon TEXT, miasto TEXT, meta_json TEXT
);
CREATE TABLE cechy (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kandydat_id TEXT, sciezka TEXT, kategoria TEXT,
    value_json TEXT, confidence REAL, evidence TEXT
);
CREATE TABLE opinie (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kandydat_id TEXT, kind TEXT, sentiment REAL, claims_json TEXT, evidence TEXT
);
CREATE TABLE flagi (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kandydat_id TEXT, cecha TEXT, opis TEXT, severity REAL
);
"""


def kategoria(path: str) -> str:
    return {
        "kat1": "dane_podstawowe",
        "kat2": "wyksztalcenie",
        "kat3": "kompetencje",
        "kat4": "dyspozycyjnosc",
        "kat5": "osobowosc",
        "kat6": "zdrowie",
        "kat7": "doswiadczenie",
    }.get(path.split(".")[0], "inne")


def save_all() -> dict:
    conn = sqlite3.connect(DB_PATH)
    conn.executescript(SCHEMA)
    n = 0
    for path in sorted(CORRECTED.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        m = Profil.model_validate(data)
        conn.execute(
            "INSERT INTO kandydaci VALUES (?,?,?,?,?,?,?,?,?)",
            (
                m.id_kandydata, m.aplikowana_rola.value, m.realny_profil_zawodowy,
                m.kat1.imie, m.kat1.nazwisko, m.kat1.email, m.kat1.telefon,
                m.kat1.miasto_bazowe, json.dumps(m.meta, ensure_ascii=False),
            ),
        )
        for sciezka, ev in walk_cechy(m):
            if sciezka.startswith("opinie") or sciezka.startswith("flagi"):
                continue
            conn.execute(
                "INSERT INTO cechy(kandydat_id, sciezka, kategoria, value_json, confidence, evidence) VALUES (?,?,?,?,?,?)",
                (m.id_kandydata, sciezka, kategoria(sciezka), json.dumps(ev.value, ensure_ascii=False), ev.confidence, ev.evidence),
            )
        for op in m.opinie:
            conn.execute(
                "INSERT INTO opinie(kandydat_id, kind, sentiment, claims_json, evidence) VALUES (?,?,?,?,?)",
                (m.id_kandydata, op.kind.value, op.sentiment_score, json.dumps(op.claims, ensure_ascii=False), op.evidence),
            )
        for fl in m.flagi:
            conn.execute(
                "INSERT INTO flagi(kandydat_id, cecha, opis, severity) VALUES (?,?,?,?)",
                (m.id_kandydata, fl.cecha, fl.opis, fl.severity),
            )
        n += 1
    conn.commit()
    counts = {
        "kandydaci": conn.execute("SELECT COUNT(*) FROM kandydaci").fetchone()[0],
        "cechy": conn.execute("SELECT COUNT(*) FROM cechy").fetchone()[0],
        "opinie": conn.execute("SELECT COUNT(*) FROM opinie").fetchone()[0],
        "flagi": conn.execute("SELECT COUNT(*) FROM flagi").fetchone()[0],
    }
    conn.close()
    print("baza:", DB_PATH, counts)
    return counts
