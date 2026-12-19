#!/usr/bin/env python3
"""Cwiczenie 3: PDF -> ekstrakcja -> korekcja -> SQLite -> raport."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / ".pydeps"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from parse_pdfs import parse_all
from extract import extract_all
from correct import correct_all
from save_db import save_all
from report import write_report


def main():
    print("1) odczyt PDF (kolumny + tabele)")
    print(parse_all(skip_existing=True))
    print("2) ekstrakcja JSON + walidacja Pydantic")
    extract_all()
    print("3) korekcja fuzzy i konflikty")
    correct_all()
    print("4) zapis SQLite")
    save_all()
    print("5) raport HITL + metryki przed/po")
    write_report()


if __name__ == "__main__":
    main()
