# Ćwiczenie 3 — czyszczenie danych (ocena 5.0)

Jeden przebieg całego potoku:

```bash
PYTHONPATH=.pydeps:. python3.12 cwiczenie_3/run.py
```

Wejście: PDF-y w `Kandydaci_wszyscy/` (albo `Kandydaci/`).
Wynik: `cwiczenie_3/kandydaci.db` oraz `cwiczenie_3/raport_jakosci.md`.

Ekstrakcję LLM wykonał agent Cursor z wbudowanym modelem. Lokalnego Ollamy nie uruchamialiśmy.

## Który plik za co odpowiada

| Wymaganie | Plik |
|-----------|------|
| Odczyt złożonych PDF (układ kolumnowy, pasek boczny, tabele) | `cwiczenie_3/parse_pdfs.py` |
| Modele Pydantic: 7 kategorii, trójki `value` / `confidence` / `evidence`, opinie | `cwiczenie_3/models.py` |
| Ekstrakcja pól z tekstu PDF, walidacja Pydantic, pętla ponowień (max 3) | `cwiczenie_3/extract.py` |
| Korekcja literówek (słownik + `rapidfuzz`), normalizacja telefonu i e-maila, konflikty CV–opinia, kara za słabe evidence | `cwiczenie_3/correct.py` |
| Zapis do bazy relacyjnej: kandydaci, cechy, opinie, flagi | `cwiczenie_3/save_db.py` |
| Raport jakości: metryki przed/po, rozkład confidence, HITL | `cwiczenie_3/report.py` |
| Orkiestracja całego potoku | `cwiczenie_3/run.py` |
| Zależności | `cwiczenie_3/requirements.txt` |

## Przebieg

1. `parse_pdfs.py` — tekst z PDF do `cwiczenie_3/data/raw/`
2. `extract.py` — JSON do `cwiczenie_3/data/extracted/` (przy błędzie walidacji: `data/retry/`)
3. `correct.py` — poprawione profile w `cwiczenie_3/data/corrected/`
4. `save_db.py` — `cwiczenie_3/kandydaci.db`
5. `report.py` — `cwiczenie_3/raport_jakosci.md`

Biblioteki: `pdfplumber`, `pydantic`, `rapidfuzz`, `sqlite3`.
