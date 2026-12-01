#!/usr/bin/env python3
"""Zapis skorygowanych profili do SQLite (encje: kandydaci, cechy, opinie, flagi)."""

from __future__ import annotations

import json
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / ".pydeps"))
sys.path.insert(0, str(ROOT))

from czyszczenie.models import ProfilKandydataExtracted, walk_evidence_fields
from czyszczenie.paths import CORRECTED_DIR, DB_PATH


SCHEMA = """
DROP TABLE IF EXISTS flagi_niespojnosci;
DROP TABLE IF EXISTS opinie;
DROP TABLE IF EXISTS cechy;
DROP TABLE IF EXISTS metryki_naprawy;
DROP TABLE IF EXISTS kandydaci;

CREATE TABLE kandydaci (
    id TEXT PRIMARY KEY,
    aplikowana_rola TEXT NOT NULL,
    realny_profil_zawodowy TEXT,
    imie TEXT,
    nazwisko TEXT,
    email TEXT,
    telefon TEXT,
    miasto TEXT,
    meta_json TEXT
);

CREATE TABLE cechy (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kandydat_id TEXT NOT NULL,
    sciezka TEXT NOT NULL,
    kategoria TEXT,
    value_json TEXT,
    confidence REAL,
    evidence TEXT,
    FOREIGN KEY (kandydat_id) REFERENCES kandydaci(id)
);

CREATE TABLE opinie (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kandydat_id TEXT NOT NULL,
    kind TEXT,
    author TEXT,
    author_role TEXT,
    sentiment_score REAL,
    claims_json TEXT,
    contradictions_json TEXT,
    evidence TEXT,
    confidence REAL,
    FOREIGN KEY (kandydat_id) REFERENCES kandydaci(id)
);

CREATE TABLE flagi_niespojnosci (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kandydat_id TEXT NOT NULL,
    cecha TEXT,
    opis TEXT,
    cv_value TEXT,
    opinion_claim TEXT,
    severity REAL,
    FOREIGN KEY (kandydat_id) REFERENCES kandydaci(id)
);

CREATE TABLE metryki_naprawy (
    kandydat_id TEXT PRIMARY KEY,
    n_corrections INTEGER,
    n_flags INTEGER,
    raw_json TEXT,
    FOREIGN KEY (kandydat_id) REFERENCES kandydaci(id)
);
"""


def _kategoria(path: str) -> str:
    if path.startswith("kat1"):
        return "dane_podstawowe"
    if path.startswith("kat2"):
        return "wyksztalcenie"
    if path.startswith("kat3"):
        return "kompetencje"
    if path.startswith("kat4"):
        return "dyspozycyjnosc"
    if path.startswith("kat5"):
        return "osobowosc"
    if path.startswith("kat6"):
        return "zdrowie"
    if path.startswith("kat7"):
        return "doswiadczenie"
    return "inne"


def load_all(db_path: Path = DB_PATH) -> dict:
    files = sorted(CORRECTED_DIR.glob("*.json"))
    conn = sqlite3.connect(db_path)
    conn.executescript(SCHEMA)
    n = 0
    for path in files:
        if path.name.startswith("_"):
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        model = ProfilKandydataExtracted.model_validate(data)
        p = model.kat1_podstawowe.personalne
        loc = model.kat1_podstawowe.lokalizacja
        conn.execute(
            """
            INSERT INTO kandydaci(
                id, aplikowana_rola, realny_profil_zawodowy,
                imie, nazwisko, email, telefon, miasto, meta_json
            ) VALUES (?,?,?,?,?,?,?,?,?)
            """,
            (
                model.id_kandydata,
                model.aplikowana_rola.value,
                model.realny_profil_zawodowy,
                p.imie,
                p.nazwisko,
                p.email,
                p.telefon,
                loc.miasto_bazowe,
                json.dumps(model.meta, ensure_ascii=False),
            ),
        )
        for sciezka, ev in walk_evidence_fields(model):
            if sciezka.startswith("opinie") or sciezka.startswith("flagi"):
                continue
            conn.execute(
                """
                INSERT INTO cechy(kandydat_id, sciezka, kategoria, value_json, confidence, evidence)
                VALUES (?,?,?,?,?,?)
                """,
                (
                    model.id_kandydata,
                    sciezka,
                    _kategoria(sciezka),
                    json.dumps(ev.value, ensure_ascii=False),
                    ev.confidence,
                    ev.evidence,
                ),
            )
        for op in model.opinie:
            conn.execute(
                """
                INSERT INTO opinie(
                    kandydat_id, kind, author, author_role, sentiment_score,
                    claims_json, contradictions_json, evidence, confidence
                ) VALUES (?,?,?,?,?,?,?,?,?)
                """,
                (
                    model.id_kandydata,
                    op.kind.value,
                    op.author,
                    op.author_role,
                    op.sentiment_score,
                    json.dumps(op.claims, ensure_ascii=False),
                    json.dumps(op.contradictions_vs_cv, ensure_ascii=False),
                    op.evidence,
                    op.confidence,
                ),
            )
        for fl in model.flagi_niespojnosci:
            conn.execute(
                """
                INSERT INTO flagi_niespojnosci(
                    kandydat_id, cecha, opis, cv_value, opinion_claim, severity
                ) VALUES (?,?,?,?,?,?)
                """,
                (
                    model.id_kandydata,
                    fl.cecha,
                    fl.opis,
                    json.dumps(fl.cv_value, ensure_ascii=False),
                    fl.opinion_claim,
                    fl.severity,
                ),
            )
        conn.execute(
            """
            INSERT INTO metryki_naprawy(kandydat_id, n_corrections, n_flags, raw_json)
            VALUES (?,?,?,?)
            """,
            (
                model.id_kandydata,
                int(model.meta.get("n_corrections") or 0),
                int(model.meta.get("n_flags") or 0),
                json.dumps(
                    {
                        "tech_corrections": model.meta.get("tech_corrections"),
                        "confidence_penalties": model.meta.get("confidence_penalties"),
                    },
                    ensure_ascii=False,
                ),
            ),
        )
        n += 1
    conn.commit()
    counts = {
        "kandydaci": conn.execute("SELECT COUNT(*) FROM kandydaci").fetchone()[0],
        "cechy": conn.execute("SELECT COUNT(*) FROM cechy").fetchone()[0],
        "opinie": conn.execute("SELECT COUNT(*) FROM opinie").fetchone()[0],
        "flagi": conn.execute("SELECT COUNT(*) FROM flagi_niespojnosci").fetchone()[0],
    }
    conn.close()
    print(json.dumps({"db": str(db_path), "loaded": n, **counts}, ensure_ascii=False, indent=2))
    return counts


def main():
    load_all()


if __name__ == "__main__":
    main()
