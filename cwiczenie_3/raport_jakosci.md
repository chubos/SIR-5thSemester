# Raport jakosci (cwiczenie 3)

Ekstrakcje zrobil agent Cursor (bez lokalnego LLM). PDF: pdfplumber (kolumny + tabele). Korekcja: rapidfuzz. Baza: SQLite.

## Metryki przed i po czyszczeniu
- przed: kompletnosc=0.1245 poprawnosc=0.9409 spojnosc=1.0 flagi=0
- po: kompletnosc=0.1245 poprawnosc=1.0 spojnosc=0.9822 flagi=7

## Confidence
- pola z wartoscia: 2189
- pewne: 1821 (83.2%)
- umiarkowane: 368 (16.8%)
- niepewne: 0 (0.0%)

## Flagi niespojnosci: 7
- 050401 / contradiction: CV deklaruje wysoki poziom, opinia zaprzecza
- 050404 / contradiction: CV vs opinia: certyfikat
- 070125 / contradiction: CV vs opinia: certyfikat
- 070409 / contradiction: CV vs opinia: certyfikat
- 070608 / contradiction: CV deklaruje wysoki poziom, opinia zaprzecza
- 070615 / contradiction: CV deklaruje wysoki poziom, opinia zaprzecza
- 070616 / contradiction: CV deklaruje wysoki poziom, opinia zaprzecza

## HITL - do recznej weryfikacji
- 040208 `kat3.znajomosc_python` = `3` (conf=0.85) - Python 3/5
- 040217 `kat3.znajomosc_python` = `3` (conf=0.85) - Python 3/5

## SQLite
- kandydaci: 393
- cechy: 22794
- opinie: 1522
- flagi: 7
