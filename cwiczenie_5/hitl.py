"""HITL: cechy z confidence < 0.7, korekta albo zatwierdzenie, zapis do SQLite."""

from __future__ import annotations

import json
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "cwiczenie_4"))

from load import db_path

PROG = 0.7


def _parse_value(raw: str):
    text = (raw or "").strip()
    if text == "" or text.lower() in {"brak danych", "null", "none"}:
        return None
    low = text.lower()
    if low in {"tak", "true"}:
        return True
    if low in {"nie", "false"}:
        return False
    try:
        if "." in text:
            return float(text)
        return int(text)
    except ValueError:
        return text


def list_low_confidence(limit: int = 80) -> list[dict]:
    conn = sqlite3.connect(db_path())
    conn.row_factory = sqlite3.Row
    rows = []
    q = """
    SELECT c.kandydat_id, k.imie, k.nazwisko, c.sciezka, c.kategoria,
           c.value_json, c.confidence, c.evidence
    FROM cechy c
    JOIN kandydaci k ON k.id = c.kandydat_id
    WHERE c.value_json IS NOT NULL AND c.value_json != 'null' AND c.confidence < ?
    ORDER BY c.confidence ASC, c.kandydat_id
    LIMIT ?
    """
    for r in conn.execute(q, (PROG, limit)):
        try:
            val = json.loads(r["value_json"])
        except Exception:
            val = r["value_json"]
        rows.append({
            "id": r["kandydat_id"],
            "imie": r["imie"],
            "nazwisko": r["nazwisko"],
            "path": r["sciezka"],
            "kat": r["kategoria"],
            "value": val,
            "confidence": float(r["confidence"] or 0),
            "evidence": r["evidence"] or "",
        })
    conn.close()
    return rows


def save_feature(candidate_id: str, path: str, value_text: str, approve: bool, evidence: str) -> dict:
    value = _parse_value(value_text)
    confidence = 1.0 if approve else 0.85
    note = (evidence or "").strip()
    suffix = " [HITL: zatwierdzone]" if approve else " [HITL: poprawione]"
    if suffix not in note:
        note = (note + suffix).strip()
    conn = sqlite3.connect(db_path())
    conn.execute(
        "UPDATE cechy SET value_json=?, confidence=?, evidence=? WHERE kandydat_id=? AND sciezka=?",
        (json.dumps(value, ensure_ascii=False), confidence, note, candidate_id, path),
    )
    conn.commit()
    conn.close()
    return {"id": candidate_id, "path": path, "value": value, "confidence": confidence, "evidence": note}
