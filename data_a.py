# -*- coding: utf-8 -*-
"""Kandydaci 01–06, grupa L05, zespół 03."""

PEOPLE = [
{
"nn": "01",
"theme_index": 0,
"name": "Anna Kowalska",
"role": "Inżynier ROS / Systemów Percepcji i Nawigacji",
"headline": "Lokalizacja, SLAM i nawigacja na pojeździe terenowym",
"city": "Wrocław",
"email": "anna.kowalska@proton.me",
"phone_main": "+48 501 334 221",
"order": ["profile", "jobs", "projects", "skills", "education", "extra"],
"section_titles": {"jobs": "Przebieg pracy", "projects": "Wybrane projekty", "extra": "Warunki współpracy"},
"profile": "Inżynierka percepcji. Od 2019-03-01 robię lokalizację i nawigację tam, gdzie GPS na chwilę znika. Kod produkcyjny piszę w C++17. W review ten sam język nazywamy CPP, a w notatce dla osób spoza zespołu dopisuję C plus plus, żeby nikt nie zgadywał skrótu. Stos, na którym pracuję, to ROS, formalnie Robot Operating System, z DDS pod spodem.",
"jobs": [
{"title": "Starsza inżynierka percepcji", "org": "Helios Mobility", "when": "03.2019 – obecnie", "place": "Wrocław",
 "points": [
    "Węzły RROS2: sterownik LiDAR, filtr chmury punktów i lokalizacja Cartografer.",
    "Narzędzia diagnostyczne do dryfu i resztek chmury piszę w Pytom i odpalam na Linuxx.",
    "Poziom C++17: 5/5, kod produkcyjny bez wsparcia seniora.",
    "Nav2 na platformie terenowej, w tym powrót na korytarz po celowym wyłączeniu GPS.",
 ]},
{"title": "Stażystka, potem inżynierka", "org": "LabRobot, Politechnika Wrocławska", "when": "01.10.2017 – 28.02.2019", "place": "Wrocław",
 "points": [
    "Mostek między Gazebo a ROS i proste regulatory na łaziku uczelnianym.",
    "Pierwsze rosbagi, odtwarzanie usterek z korytarza laboratorium.",
 ]},
],
"education": [
{"title": "Magister, robotyka i automatyka", "org": "Politechnika Wrocławska, wydział mechaniczny. Uczelnia techniczna.", "when": "2018–2019, dyplom maj 2019"},
{"title": "Inżynier, robotyka i automatyka", "org": "Politechnika Wrocławska", "when": "2014–2018"},
],
"skills": [
("ROS 2 i DDS", "5/5"),
("C++17", "5/5"),
("Algorytmy SLAM i nawigacja", "5/5"),
("Python 3", "4/5"),
("Symulacja Gazebo", "4/5"),
("Język angielski", "C1"),
("Język niemiecki", "A2"),
],
"skills_prose": "Warsztat to ROS 2, C++17 i SLAM. Python 3 trzymam do narzędzi, Gazebo do powtórek scen, angielski C1, niemiecki A2.",
"projects": [
{"title": "Tor-4, lokalizacja bez GPS", "when": "2024–2026",
 "points": [
    "Dwa skanery i kamera, spójność TF przy gubionej synchronizacji na wyboju.",
    "Kryterium zaliczenia: pojazd wraca na narysowany korytarz po wyłączeniu GPS.",
 ]},
{"title": "Pakiet filtracji chmury", "when": "2023",
 "points": ["Węzeł do odrzucania pyłu i deszczu, używany na dwóch platformach Helios."]},
],
"extra": [
"Status: zatrudniona. Okres wypowiedzenia: 30 dni.",
"Oczekiwania: 20 000–22 000 zł brutto. Umowa UoP, pełny etat.",
"Relokacja: tak. Paszport ważny. Poligon: do 30% czasu.",
"Prawo jazdy kat. B. Certyfikatu ISO 26262 nie mam. SEP: nie.",
"Model pracy: stacjonarna albo hybryda. Dojazd do 40 minut.",
],
"lm_place_date": "Wrocław, 14 września 2026",
"lm_recipient": "Zespół projektowy\nplatformy autonomicznej",
"lm_subject": "Aplikacja na rolę inżyniera ROS / systemów percepcji i nawigacji",
"lm": """Szanowni Państwo,

ubiegam się o rolę inżyniera ROS / systemów percepcji i nawigacji w zespole platformy autonomicznej. Od marca 2019 robię tę pracę w Helios Mobility: lokalizacja, SLAM i nawigacja na pojeździe, który ma jechać dalej, kiedy GPS na chwilę znika. Szukam zespołu, w którym percepcja jest częścią architektury, a nie demonstratorem dokładanym na koniec kwartału.

W węzłach, które utrzymuję, stos nazywa się raz ROS, raz Robot Operating System, zależnie od tego, czy rozmawiam z programistą, czy z dostawcą. Przy integracji z nawigacją wchodzi u nas jeszcze RROS2 i tego skrótu używam w dzienniku zmian. Kod produkcyjny piszę w C++17. Na tablicy sprintu ten język podpisujemy CPP, a w mailu do mechaników zostawiam rozwinięcie C plus plus, bo skrót bywa dla nich pusty. W CV wpisałam poziom 5/5 i kod produkcyjny bez wsparcia seniora, bo tak wygląda mój ostatni rok: sama domykam drogę od wiadomości na DDS do poprawki w estymacji. Narzędzia, które liczą dryf, mam w Pytom i odpalam je na Linuxx.

Projekt, który chcę pokazać na rozmowie, nazywa się Tor-4. Dwa skanery, kamera i lokalizacja Cartografer. Najwięcej czasu zjadła nie sama mapa, tylko spójność ram, gdy jeden sensor gubił synchronizację na wyboju. Doszliśmy do jazdy, w której po celowym wyłączeniu GPS pojazd wracał na korytarz narysowany przez nas, nie przez przypadek. Obok tego stoi Nav2 na platformie terenowej. Nie sprzedaję tego jako gotowego produktu na każdą pogodę. Deszcz i pył dalej psują krawędzie przeszkód i właśnie to chcę robić u Państwa.

Z mechaniką i elektroniką siadam przy jednej maszynie. Jak ktoś przesuwa LiDAR o kilka centymetrów, poprawiam model, zamiast udawać, że kalibracja z zeszłego miesiąca nadal jest prawdą. Jak zmienia się takt na magistrali, sprawdzam, czy znaczniki czasu dalej nadają się do filtru. Nie lubię statusu, z którego nie wynika, co jutro jedzie na plac. Wolę krótki log i jedną decyzję.

Jestem zatrudniona, okres wypowiedzenia to 30 dni. Oczekiwania brutto to 20–22 tys. zł, umowa UoP, pełny etat. Mieszkam we Wrocławiu, relokacja jest możliwa, paszport mam ważny, na poligon mogę jechać do około 30% czasu. Angielski C1, niemiecki A2, prawo jazdy kategorii B. Certyfikatu ISO 26262 nie mam i nie będę tego dopisywać. Narazie nie szukam roli czysto kierowniczej. Chcę wogole zostać przy estymacji i przy pojeździe. Na rozmowę przywiozę fragment logu z Tor-4. To mówi o mnie więcej niż lista bibliotek, a moje doswiadczenie i umiejetnosci najłatwiej ocenić na konkretnym rozwiazaniu, nie na slajdzie.

Z poważaniem
Anna Kowalska
tel. 501-334-221""",
"opinions": [
{"kind": "positive", "author": "dr inż. Helena Borkowska", "author_role": "Kierowniczka zespołu percepcji, Helios Mobility",
 "date": "2 października 2026", "subject": "Opinia o Annie Kowalskiej",
 "body": """Pracuję z Anną Kowalską od 2020 roku, najpierw jako jej tech lead, potem jako kierowniczka zespołu percepcji w Helios Mobility. Piszę tę opinię na jej prośbę, bo odchodzi do projektu, w którym lokalizacja ma być częścią pojazdu, a nie osobnym pokazem.

Anna dowozi rzeczy, które da się powtórzyć na placu. Przy Tor-4 to ona pilnowała spójności ram TF, kiedy jeden ze skanerów gubił synchronizację. Nie znikała w dyskusji o nazwach pakietów. Jak jazda się rozjeżdżała, przynosiła log i konkretną hipotezę, a nie ogólne „filtr nie działa”. Z mechanikami rozmawia spokojnie. Jak ktoś przesunął mocowanie, poprawiała model tego samego dnia, zamiast bronić starej kalibracji.

Na pojeździe jest opanowana. Przy głośnym teście nie podnosi głosu i nie zrzuca winy na sąsiedni zespół, zanim sprawdzi własny węzeł. Młodszym tłumaczy rosbag tak, żeby dało się odtworzyć usterkę bez jej obecności. Angielski ma swobodny, review z dostawcą sensora prowadziła bez tłumacza.

Rekomenduję ją do roli przy percepcji i nawigacji. Najlepiej pracuje tam, gdzie wynikem jest jazda, nie raport. Jeśli szukacie osoby, która dowiezie lokalizację na platformie terenowej i nie zgubi się na styku z mechaniką, Anna jest trafnym wyborem."""},
{"kind": "negative", "author": "inż. Krzysztof Maj", "author_role": "Programista nawigacji, Helios Mobility",
 "date": "2026-09-28", "subject": "Uwagi do opisu kompetencji Anny Kowalskiej",
 "body": """Jestem w tym samym zespole co Anna od trzech lat i czytałem jej CV, zanim je wysłała. Muszę napisać wprost, bo opis języka się nie zgadza z tym, co widzę w repozytorium.

W CV jest zdanie, że oddaje kod produkcyjny bez wsparcia seniora i że C++17 ma na 5/5. Tak nie było. Anna nie zna podstaw C plus plus: myli referencję ze wskaźnikiem, a czas życia obiektu przy callbacku DDS kończy się u niej awarią, którą potem zamyka ktoś inny. Przez ostatni rok co najmniej kilka jej zmian weszło do gałęzi dopiero po mojej poprawce. Nie chodzi o styl. Chodzi o podstawy, bez których ten kod nie powinien być nazywany samodzielnym.

Narzędzia w Pytom, o których pisze, uruchamiają się na jej laptopie i często na niczym innym. Ścieżki ma wpisane na sztywno, a opis w README nie wystarcza, żeby drugi komputer doszedł do tego samego wykresu. Przy Tor-4 mapa i jazda były prawdziwe, tego nie odbieram. Nie wolno jednak przenosić tego wyniku na poziom języka.

Nie blokuję jej odejścia. Proszę tylko, żeby ocena CPP nie opierała się na tym jednym zdaniu z CV. Do roli, w której C plus plus jest codziennością bez seniora obok, nie mam podstawy jej rekomendować. Jak trzeba to skonfrontować, numer, z którego do niej dzwonię przy awarii, mam zapisany jako 48501334221."""},
{"kind": "negative", "author": "mgr inż. Igor Sowa", "author_role": "Integrator poligonowy, Helios Mobility",
 "date": "28.09.2026", "subject": "Opinia z integracji poligonowej",
 "body": """Integruję buildy percepcji na pojeździe i z Anną Kowalską mijam się przy każdej kampanii od 2023 roku. Opinia dotyczy terminów i kompletności paczki, nie jej osoby prywatnie.

Na plac build przychodzi u niej późno i często bez listy tego, co wolno ruszać. Dwa razy w sezonie 2025 dostałem węzeł lokalizacji w południe, a jazda była o 14:00. Logi z poprzedniej nocy nie były opisane, więc pierwsza godzina szła na zgadywanie, który rosbag jest właściwy. Jak coś nie wstaje, Anna jest dostępna telefonicznie i to doceniam, ale zespół poligonowy nie powinien być jej pierwszym testerem.

Komunikacja na miejscu jest w porządku, nie kłóci się o dostęp do maszyny. Problem jest wcześniej: paczka, która u niej „już działa”, u nas jeszcze nie ma opisu zależności. Przez to kampania stoi, a okno na tor się nie przesuwa.

Nie napiszę, że nie nadaje się do pracy przy pojeździe. Napiszę, że w obecnym rytmie integracja z nią jest droższa, niż wynika z CV. Do roli, w której percepcja ma być wpinana w kampanię bez osobnego opiekuna, miałbym zastrzeżenie."""},
{"kind": "neutral", "author": "Hanna Lisiecka", "author_role": "Kierowniczka projektu Tor-4, Helios Mobility",
 "date": "6 października 2026", "subject": "Informacja o współpracy projektowej",
 "body": """Prowadziłam projekt Tor-4, w którym Anna Kowalska odpowiadała za lokalizację. Znam jej pracę z raportów, jazd i spotkań, nie z review kodu. Dlatego nie potwierdzam ani nie podważam wpisu o samodzielności w CPP.

W zakresie, który widziałam, dowoziła kolejne wersje lokalizacji w rytmie dwutygodniowym. Raz w kwartale termin jazdy demonstracyjnej przesunęła o kilka dni, zwykle po zmianie mocowania sensora, nie po cichym zniknięciu. Na statusie mówi krótko. Jak nie wie, mówi że nie wie, i wraca z logiem, a nie z obietnicą.

Z zespołem mechaniki nie miała otwartego konfliktu. Były tarcia o to, kto aktualizuje model po przesunięciu LiDAR-u, i zwykle kończyły się poprawką modelu, nie eskalacją. Relokacji nie testowaliśmy. Sama deklarowała, że może wyjechać, ale w Heliosie wyjazdy były krótkie i nie na tym opierałam plan.

Nie składam rekomendacji ani odrzucenia. Do roli przy lokalizacji na pojeździe ma realny fragment doświadczenia. Decyzja, czy ten fragment wystarcza, zależy od tego, jak mocno potrzebujecie osoby od razu samodzielnej w całym stosie, a tego z mojej pozycji nie rozstrzygnę."""},
],
"checks": {
"cv_claim": "kod produkcyjny bez wsparcia seniora",
"denial": "nie zna podstaw C plus plus",
"typos": ["RROS2", "Cartografer", "Pytom", "Linuxx"],
"diacritics": ["doswiadczenie", "umiejetnosci", "rozwiazaniu"],
"spelling": ["Narazie", "wogole"],
"synonyms": ["C++17", "CPP", "C plus plus", "Robot Operating System"],
"phones": ["+48 501 334 221", "501-334-221", "48501334221"],
"dates": ["2019-03-01", "03.2019", "września 2026"],
},
},
]
