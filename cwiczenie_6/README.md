# Cwiczenie 6 — testy i ewaluacja

Najpierw uruchom pulpit:

```bash
PYTHONPATH=.pydeps:. python3.12 -m streamlit run cwiczenie_5/app.py
```

Potem scenariusze testowe:

```bash
PYTHONPATH=.pydeps:. python3.12 cwiczenie_6/run_tests.py
```

Wynik: `cwiczenie_6/wyniki_testow.json`.

Scenariusze 5.0: zespol 6 osob, What-If (przypiecie i wykluczenie), HITL korekta lat doswiadczenia Inzyniera ROS i wplyw na sklad.

Ostatni przebieg: zespol 41.4782, What-If pin i exclude zmieniaja sklad, HITL 060214 lata 9.0 -> 0 zmienia Inzyniera ROS na 060503. Po tescie baza jest przywracana. Raport opisowy jest w Dokumentacja.docx, sekcja 7.
