# Cwiczenie 4 — silnik rekomendacji

```bash
PYTHONPATH=.pydeps:. python3.12 cwiczenie_4/run.py
```

Wejscie: `cwiczenie_3/kandydaci.db`.
Wynik: `cwiczenie_4/wyniki_rekomendacji.json` (Top-10 na kazda role, zespol 6 osob, SHAP).

API dla UI: `cwiczenie_4/api.py` (`rank_role`, `optimize_team`, `explain`, `run`).

Biblioteki: sentence-transformers, torch, lightgbm (LGBMRanker), scipy (macierze + milp), shap, numpy.
