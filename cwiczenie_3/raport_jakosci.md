# Raport jakości danych (ćwiczenie 3)

## Notatka metodyczna

Ekstrakcję wykonał agent Cursor z wbudowanym modelem językowym. Lokalnego modelu (Ollama) nie uruchamialiśmy ze względu na ograniczenia sprzętowe. Odczyt PDF-ów wykonuje `pdfplumber` z podziałem na kolumny oraz z wyodrębnieniem tabel. Korekcja opiera się na słowniku i bibliotece `rapidfuzz`. Wyniki zapisujemy w bazie SQLite.

Pliki: `parse_pdfs.py` (PDF), `models.py` (Pydantic), `extract.py` (ekstrakcja i ponowienia), `correct.py` (korekcja i konflikty), `save_db.py` (SQLite), `report.py` (ten raport), `run.py` (całość).

## Metryki przed i po czyszczeniu

| Etap | Kompletność | Poprawność formatu | Spójność | Liczba flag |
|------|-------------|--------------------|----------|-------------|
| przed korekcją | 0,1245 | 0,9409 | 1,0000 | 0 |
| po korekcji | 0,1245 | 1,0000 | 0,9822 | 7 |

Spadek spójności po korekcji wynika z wykrycia sprzeczności między CV a opiniami.

## Rozkład pewności (confidence)

Spośród pól z wartością (2189):

- pewne: **1821** (83,2%)
- umiarkowane: **368** (16,8%)
- niepewne: **0** (0,0%)

## Flagi niespójności (7)

- kandydat `050401`: CV deklaruje wysoki poziom kompetencji, a opinia temu zaprzecza.
- kandydat `050404`: Rozbieżność między CV a opinią w sprawie certyfikatu.
- kandydat `070125`: Rozbieżność między CV a opinią w sprawie certyfikatu.
- kandydat `070409`: Rozbieżność między CV a opinią w sprawie certyfikatu.
- kandydat `070608`: CV deklaruje wysoki poziom kompetencji, a opinia temu zaprzecza.
- kandydat `070615`: CV deklaruje wysoki poziom kompetencji, a opinia temu zaprzecza.
- kandydat `070616`: CV deklaruje wysoki poziom kompetencji, a opinia temu zaprzecza.

## Human-in-the-Loop — rekordy do ręcznej weryfikacji

Poniższe cechy mają krótki cytat źródłowy, dlatego warto je sprawdzić ręcznie.

- kandydat `040208`, cecha `kat3.znajomosc_python` = `3` (pewność 0,85) — cytat źródłowy: Python 3/5
- kandydat `040217`, cecha `kat3.znajomosc_python` = `3` (pewność 0,85) — cytat źródłowy: Python 3/5

## Stan bazy SQLite

- `kandydaci`: 393
- `cechy`: 22794
- `opinie`: 1522
- `flagi`: 7

## Pliki wynikowe

- `cwiczenie_3/data/raw/` — tekst wyciągnięty z PDF
- `cwiczenie_3/data/extracted/` — profile po ekstrakcji
- `cwiczenie_3/data/corrected/` — profile po korekcji
- `cwiczenie_3/kandydaci.db` — baza relacyjna
- `cwiczenie_3/raport_jakosci.md` — ten raport
