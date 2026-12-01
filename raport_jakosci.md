# Raport jakosci bazy kandydatow (instrukcja 3, ocena 5.0)

## Notatka metodyczna

Ekstrakcje LLM wykonal **agent Cursor (model wbudowany)**, bez lokalnego Ollama/Qwen - ze wzgledu na ograniczenia sprzetowe. Parsing PDF: pdfplumber z podzialem kolumn (sidebar/main). Korekcja: rapidfuzz + slownik wzorcowy + reguly konfliktow CV vs opinia. Baza: SQLite.

## Rozklad confidence

- Liczba pol z trojka evidence: **2929**
- pewne: **2388** (81.5%)
- umiarkowane: **510** (17.4%)
- niepewne: **31** (1.1%)

## Flagi niespojnosci (konflikty CV vs opinie)

Lacznie flag: **15**

- `040120` / `contradiction`: Certyfikat wygasly wg opinii (severity=0.7)
- `050215` / `contradiction`: Certyfikat wygasly wg opinii (severity=0.7)
- `050401` / `znajomosc_cpp`: CV deklaruje wysoki poziom, opinia negatywna podwaza kompetencje jezykowe (severity=0.8)
- `050401` / `contradiction`: CV deklaruje wysoki poziom jezyka, opinia zaprzecza (severity=0.7)
- `050403` / `contradiction`: Konflikt poziomu Pythona (severity=0.7)
- `050403` / `contradiction`: Opinia obniza poziom kompetencji vs CV (severity=0.7)
- `050404` / `contradiction`: CV vs opinia: certyfikat (severity=0.7)
- `050408` / `contradiction`: Certyfikat wygasly wg opinii (severity=0.7)
- `050412` / `contradiction`: Certyfikat wygasly wg opinii (severity=0.7)
- `070125` / `contradiction`: CV vs opinia: certyfikat (severity=0.7)
- `070405` / `contradiction`: Certyfikat wygasly wg opinii (severity=0.7)
- `070409` / `contradiction`: CV vs opinia: certyfikat (severity=0.7)
- `070608` / `contradiction`: CV deklaruje wysoki poziom jezyka, opinia zaprzecza (severity=0.7)
- `070615` / `contradiction`: CV deklaruje wysoki poziom jezyka, opinia zaprzecza (severity=0.7)
- `070616` / `contradiction`: CV deklaruje wysoki poziom jezyka, opinia zaprzecza (severity=0.7)

## Human-in-the-Loop - rekordy do weryfikacji

Cechy z niska pewnoscia, slabym cytatem lub po konflikcie. Ponizej evidence zrodlowe.

- **040201** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040202** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040203** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040204** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040205** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040206** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040207** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040207** `kat7_doswiadczenie.staz.lata_doswiadczenia_automotive` = `23.1` (conf=0.40)
  - evidence: _ół: 9 osób. Domeny: automotive, robotyka na hałas: nie. Dopuszczenie do przemysłowa. Doświadczenie p_
- **040208** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040208** `kat3_techniczne.programowanie.znajomosc_python` = `3` (conf=0.85)
  - evidence: _Python 3/5_
- **040209** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040209** `kat7_doswiadczenie.staz.lata_doswiadczenia_automotive` = `19.6` (conf=0.40)
  - evidence: _ół: 6 osób. Domeny: automotive, robotyka przemysłowa. Doświadczenie poligonowe: tak. Portfolio: http_
- **040210** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040211** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040212** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040213** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040214** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040214** `kat7_doswiadczenie.staz.lata_doswiadczenia_automotive` = `21.0` (conf=0.40)
  - evidence: _ół: 7 osób. Domeny: automotive, robotyka przemysłowa. Doświadczenie poligonowe: tak. Portfolio: http_
- **040215** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040216** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040217** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040217** `kat3_techniczne.programowanie.znajomosc_python` = `3` (conf=0.85)
  - evidence: _Python 3/5_
- **040218** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040218** `kat7_doswiadczenie.staz.lata_doswiadczenia_automotive` = `25.2` (conf=0.40)
  - evidence: _ł: 10 osób. Domeny: automotive, robotyka przemysłowa. Doświadczenie poligonowe: tak. Portfolio: http_
- **040302** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040302** `kat1_podstawowe.status.okres_wypowiedzenia_dni` = `0` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040305** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040305** `kat1_podstawowe.status.okres_wypowiedzenia_dni` = `0` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040310** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040313** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040314** `kat7_doswiadczenie.staz.lata_doswiadczenia_automotive` = `8.4` (conf=0.40)
  - evidence: _zeniem w projektach automotive i maszyn rolniczych. Certyfikowana inżynier ISO26262 / Functional Saf_
- **040318** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040318** `kat7_doswiadczenie.staz.lata_doswiadczenia_automotive` = `21.7` (conf=0.40)
  - evidence: _Next, Polarion ALM, automotive. Specjalizuję się w inżynierii wymagań (DOORS Next, Req IF, INCOSE Gu_
- **040501** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040503** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040504** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040506** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040506** `kat1_podstawowe.status.okres_wypowiedzenia_dni` = `0` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040509** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040509** `kat7_doswiadczenie.staz.lata_doswiadczenia_automotive` = `20.3` (conf=0.40)
  - evidence: _Software Engineer – automotive (AUTOSAR, ISO 26262) Katowice • +48 660-218-447 • damian.pawlak@examp_
- **040510** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040512** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040513** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040515** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040516** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040517** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040602** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040611** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **040613** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **050102** `kat7_doswiadczenie.staz.lata_doswiadczenia_ogolne` = `6.0` (conf=0.39)
  - evidence: _az;poprzedniprojekt:2020-09do Programowanie:C-sharp, 2022/04 CPP,HLSL/ShaderGraph Oprogramowan_
- **050202** `kat6_zdrowie.zdolnosc_medyczna.zgoda_na_prace_w_nocy` = `True` (conf=0.45)
  - evidence: _(brak cytatu)_
- **050202** `kat7_doswiadczenie.staz.lata_doswiadczenia_automotive` = `3.5` (conf=0.40)
  - evidence: _la klienta z branży automotive › Weights & Biases Asystentka badawcza › CVAT › Git Laboratorium Perc_
- **050204** `kat7_doswiadczenie.staz.lata_doswiadczenia_automotive` = `11.2` (conf=0.40)
  - evidence: _iadczeniem w branży automotive. Prowadzę analizy HARA, FMEA i FTA oraz przygotowuję safety case dla_
- **050206** `kat7_doswiadczenie.staz.lata_doswiadczenia_automotive` = `7.0` (conf=0.40)
  - evidence: _ijać się w kierunku automotive. Zatrudnienie Junior Embedded Developer, Podkarpackie Systemy Wbudowa_
- **050211** `kat7_doswiadczenie.staz.lata_doswiadczenia_automotive` = `6.3` (conf=0.40)
  - evidence: _evel (2023) - ISTQB Automotive Software Tester (2024) - Prawo jazdy kat. B - hobby: taniec towarzysk_
- **050215** `kat7_doswiadczenie.staz.lata_doswiadczenia_automotive` = `10.5` (conf=0.40)
  - evidence: _CAN FD · CANopen · Automotive Ethernet (100BASE-T1) Języki angielski – C1 · szwedzki – A2 Certyfika_
- **050216** `kat7_doswiadczenie.staz.lata_doswiadczenia_automotive` = `7.0` (conf=0.40)
  - evidence: _i FMEA dla klientów automotive ▪ tworzenie wymagań bezpieczeństwa funkcjonalnego ▪ wspieranie przygo_
- **050301** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **050302** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_
- **050303** `kat1_podstawowe.status.status_zatrudnienia` = `dostepny_od_zaraz` (conf=0.45)
  - evidence: _(brak cytatu)_

## Metryki przed / po czyszczeniu

- **przed**: kompletnosc=0.128, format=1.000, spojnosc=1.000
- **po**: kompletnosc=0.128, format=1.000, spojnosc=0.994

## Stan bazy SQLite

- `kandydaci`: 393
- `cechy`: 22794
- `opinie`: 1522
- `flagi_niespojnosci`: 15
- `metryki_naprawy`: 393

## Pliki wynikowe

- `data/raw/` - tekst + layout z PDF
- `data/extracted/` - drafty po ekstrakcji agenta
- `data/corrected/` - po fuzzy + konfliktach
- `kandydaci.db` - baza relacyjna
- `data/metrics/before_after.json` - metryki per kandydat
