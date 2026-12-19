# Ćwiczenie 4 — profilowanie semantyczne i silnik rekomendacji (ocena 5.0)

```bash
PYTHONPATH=.pydeps:. python3.12 cwiczenie_4/run.py
```

Najpierw musi powstać baza z ćwiczenia 3: `cwiczenie_3/kandydaci.db`.

Wynik: `cwiczenie_4/wyniki_rekomendacji.json` — ranking Top-10 dla każdej z sześciu ról, optymalny zespół 6 osób oraz uzasadnienia decyzji (wkład kategorii i wartości SHAP).

API dla przyszłego interfejsu: `cwiczenie_4/api.py` (`rank_role`, `optimize_team`, `explain`, `run`).

## Który plik za co odpowiada

| Wymaganie | Plik |
|-----------|------|
| Odczyt rekordów z bazy SQLite z ćwiczenia 3; brak wartości traktowany jako 0 | `cwiczenie_4/load.py` |
| Osadzenia `sentence-transformers` dla 7 kategorii, waga `confidence`, dwa kanały (kompetencyjny i behawioralny), indeks macierzy | `cwiczenie_4/embed.py` |
| Cechy rankingu, reguły ochronne (must-have z zajęć 1, flagi, profil spoza inżynierii) | `cwiczenie_4/rank.py` |
| Learning-to-Rank (`LGBMRanker`) i ranking Top-K per rola | `cwiczenie_4/rank.py` |
| Dobór zespołu 6 osób (1 osoba na rolę, programowanie całkowitoliczbowe) | `cwiczenie_4/team.py` |
| Uzasadnienie decyzji: dekompozycja 7 kategorii oraz SHAP | `cwiczenie_4/explain.py` |
| Interfejs programistyczny zwracający ustrukturyzowany JSON | `cwiczenie_4/api.py` |
| Uruchomienie całości i zapis wyniku | `cwiczenie_4/run.py` |
| Zależności z przypiętymi wersjami | `cwiczenie_4/requirements.txt` |

## Przebieg

1. `load.py` wczytuje kandydatów, cechy z trójkami evidence, opinie i flagi.
2. `embed.py` buduje wektory MiniLM, skaluje je pewnością i zapisuje indeks w `cwiczenie_4/index/wektory.npz`.
3. `rank.py` liczy ranking dla sześciu ról z karami za niespełnione wymagania.
4. `team.py` wybiera zespół (`scipy.optimize.milp`).
5. `explain.py` przygotowuje uzasadnienie dla UI.
6. `api.py` i `run.py` składają JSON.

Biblioteki: `sentence-transformers`, `torch`, `lightgbm` (`LGBMRanker`), `scipy` (macierze i `milp`), `shap`, `numpy`.
