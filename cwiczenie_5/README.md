# Cwiczenie 5 — interfejs rekrutera

Kod UI jest w tym folderze. Silnik rankingu i zespolu zostaje w `cwiczenie_4/`, baza w `cwiczenie_3/`.

```bash
PYTHONPATH=.pydeps:. python3.12 -m streamlit run cwiczenie_5/app.py
```

Wejscie: `cwiczenie_3/kandydaci.db` oraz indeks `cwiczenie_4/index/wektory.npz`.

Widoki: ranking Top-K, karta kandydata z SHAP i evidence, zespol What-If, HITL z zapisem do SQLite.
