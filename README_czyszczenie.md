# Czyszczenie danych kandydatow (instrukcja 3, ocena 5.0)

Pipeline: PDF -> tekst/layout -> ekstrakcja (agent Cursor) -> Pydantic + retry ->
fuzzy/konflikty -> SQLite + raport HITL.

## Zalozenie metodyczne (backend LLM)

Lokalnego LLM (Ollama / Qwen2-VL) **nie uruchamiamy** — na tym sprzecie 7B/8B
nie ma sensu. Role Vision-Language / ekstrakcji JSON z dowodem (`value` /
`confidence` / `evidence`) pelni **agent Cursor z modelem wbudowanym**.
Skrypty Python robia parsing, walidacje, fuzzy matching, konflikty, SQLite i raport.

## Struktura

```
czyszczenie/
  parse_pdfs.py              # pdfplumber + podzial kolumn (sidebar/main)
  models.py                  # Pydantic: EvidenceValue + 7 kategorii + opinie
  agent_extract.py           # ekstrakcja z data/raw/ + retry Pydantic (max 3)
  validate_pydantic.py       # walidacja draftow, kolejka data/retry/
  dictionary.py              # slownik technologii / literowki
  correct_and_conflicts.py   # rapidfuzz + reguly CV vs opinia
  sqlite_load.py             # kandydaci.db
  quality_report.py          # raport_jakosci.md
data/
  raw/{id}/                  # CV/LM/O1..O4 .md/.txt + layout.json
  extracted/{id}.json        # draft po ekstrakcji
  corrected/{id}.json        # po fuzzy + konfliktach
  metrics/before_after.json
  retry/                     # bledy walidacji (jesli sa)
kandydaci.db
raport_jakosci.md
```

## Wymagania

Python 3.12+, paczki w `.pydeps/` (juz zainstalowane lokalnie):

- pydantic, rapidfuzz, pdfplumber

```bash
PYTHONPATH=.pydeps:. python3.12 -m czyszczenie.parse_pdfs
PYTHONPATH=.pydeps:. python3.12 -m czyszczenie.agent_extract
PYTHONPATH=.pydeps:. python3.12 -m czyszczenie.validate_pydantic
PYTHONPATH=.pydeps:. python3.12 -m czyszczenie.correct_and_conflicts
PYTHONPATH=.pydeps:. python3.12 -m czyszczenie.sqlite_load
PYTHONPATH=.pydeps:. python3.12 -m czyszczenie.quality_report
```

## Co realizuje wymagania 5.0

1. **Zlozony odczyt PDF** — uklady wielokolumnowe (sidebar/main), bez mieszania kolumn.
2. **Modele Pydantic z trojkami** evidence dla kluczowych cech + modele opinii
   (`kind`, `sentiment_score`, `claims`, `contradictions_vs_cv`).
3. **LLM + retry** — ekstrakcja przez agenta Cursor, walidacja Pydantic, petla poprawy.
4. **Hybryda** — slownik + rapidfuzz (prog 80%), kara confidence po fuzzy;
   reguly konfliktow CV vs opinia negatywna.
5. **SQLite + HITL** — encje kandydat/cecha/opinia/flaga; raport z rozkladem
   confidence i lista evidence do weryfikacji czlowieka; metryki przed/po.

Wejscie: folder `Kandydaci_wszyscy/` (pelny zestaw zespolow). Nadpisz zrodlo: `KANDYDACI_DIR=Kandydaci`.

Szybki pelny przebieg: `PYTHONPATH=.pydeps:. python3.12 -m czyszczenie.run_pipeline --workers=8`
