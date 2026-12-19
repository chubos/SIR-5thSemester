# Cwiczenie 3 — czyszczenie danych

Jeden przebieg:

```bash
PYTHONPATH=.pydeps:. python3.12 cwiczenie_3/run.py
```

Kolejnosc: `parse_pdfs.py` (kolumny + tabele) -> `extract.py` (Pydantic + retry) -> `correct.py` (rapidfuzz) -> `save_db.py` -> `report.py` (metryki przed/po + HITL).

Wynik: `cwiczenie_3/kandydaci.db` oraz `cwiczenie_3/raport_jakosci.md`.

Ekstrakcje LLM zrobil agent Cursor (bez Ollamy). Biblioteki: pdfplumber, pydantic, rapidfuzz, sqlite3.
