# -*- coding: utf-8 -*-
"""Kandydaci 14–18."""

PEOPLE = [
{
"nn": "14",
"theme_index": 13,
"name": "Michał Adamczyk",
"role": "Architekt Systemowy Autonomii",
"headline": "Stan misji, QoS, opis trybów",
"city": "Gliwice",
"email": "michal.adamczyk@modelab.pl",
"phone_main": "+48 663 214 780",
"order": ["education", "projects", "jobs", "skills", "profile", "extra"],
"section_titles": {"education": "Wykształcenie i stopień", "projects": "Dorobek i realizacje"},
"profile": "Opisuję stany misji tak, żeby pojazd miał jeden tryb, nie trzy nakładające się. ROS, formalnie Robot Operating System, jest u mnie źródłem zdarzeń. Interfejs w C++17 przeglądam. W repozytorium ten sam język podpisujemy CPP, a w rozdziale dla osoby spoza zespołu zostawiam C plus plus. Publikacje: 4, patenty: 2.",
"jobs": [
{"title": "Architekt trybów", "org": "ModeLab", "when": "2012-10-01 – obecnie", "place": "Gliwice",
 "points": [
    "Maszyna stanów misji, przejścia, warunki odrzucenia trybu.",
    "Mapa QoS na DDS, sceny regresji w Gazeboo, narzędzia w Pytom.",
    "Integracja z obrazem RROS2 przy przekazaniu na pojazd.",
 ]},
],
"education": [
{"title": "Doktor, informatyka", "org": "Politechnika Śląska. Uczelnia techniczna.", "when": "2014–2019"},
{"title": "Magister, informatyka", "org": "Politechnika Śląska", "when": "2008–2013"},
],
"skills": [("Architektura trybów", "5/5"), ("C++17", "4/5"), ("ROS 2", "4/5"), ("Angielski", "C1"), ("Niemiecki", "B1")],
"skills_prose": "Stany misji, DDS, angielski C1, automotive w CV jako 11 lat, C++17 na przeglądzie.",
"projects": [
{"title": "Maszyna stanów misji", "when": "10.2012 – 2026",
 "points": ["Jawne przejścia, zakaz cichego wejścia w tryb autonomiczny bez warunku."]},
{"title": "Dorobek", "when": "2015–2024",
 "points": ["W CV: cztery publikacje i dwa patenty. Szczegóły na końcu życiorysu, bez listy DOI przy każdym punkcie."]},
],
"extra": [
"Status: zatrudniony. Wypowiedzenie: 90 dni. Oczekiwania: 30–36 tys. zł brutto.",
"Relokacja: ograniczona, baza Gliwice. Umowa: UoP, pełny etat, hybryda.",
"Angielski C1. Prelekcje: tak. B+R: tak. Paszport ważny. Poligon: rzadko.",
"Prawo jazdy kat. B: tak. ISO 26262: nie. Dojazd: 30 minut.",
],
"lm_place_date": "Gliwice, 8 października 2026",
"lm_recipient": "Zespół projektowy\nplatformy autonomicznej",
"lm_subject": "Aplikacja na architekta systemowego autonomii",
"lm": """Szanowni Państwo,

ubiegam się o rolę architekta systemowego autonomii, od strony stanu misji, nie od strony kolejnego węzła. W ModeLab od 2012-10-01 opisuję tryby, w których pojazd wolno mu jechać, i warunki, przy których ma tego nie robić. Szukam programu, w którym stan jest jeden.

Zdarzenia biorę z ROS. W rozdziale piszę Robot Operating System, żeby recenzja spoza zespołu nie utknęła na skrócie. Obraz, który idzie na pojazd, u nas nadal podpisuje się RROS2 i tej naklejki nie udaję, że nie ma. Interfejs przeglądam w C++17. W repozytorium zostaje CPP, a w piśmie do osoby, która nie kompiluje, dopisuję C plus plus. Regresję trybów trzymam w Gazeboo, drobne sprawdzenia w Pytom. W CV, w sekcji dorobku, stoi: publikacje: 4, patenty: 2. Ten sam start pracy, październik 2012, zapisuję też jako 10.2012.

Do zespołu chcę wnieść zakaz cichego wejścia w autonomię. Przejście ma być jawne. QoS na DDS ma być opisany tam, gdzie ktoś później szuka, dlaczego próbka nie doszła. Jedenaście lat, które przypisuję automotive, i angielski C1 są po to, żeby ten opis obronić na przeglądzie, nie tylko w zeszycie.

Jestem zatrudniony, wypowiedzenie 90 dni. Oczekuję 30–36 tys. zł brutto, UoP, hybryda, Gliwice jako baza. Paszport ważny. Na poligon jadę rzadko, przy odbiorze trybu, nie jako kierowca kampanii. Prawo jazdy kategorii B mam.

Narazie nie szukam roli od samego publikowania. Chcę wogole zostać przy maszynie stanów. Start, o który pyta kadra, to października 2012, i tej daty nie będę przesuwał pod ładniejszy rok. Jak ktoś będzie pytał o dorobek, jestem gotów rozwinąć, kto był wspolautor i który artykul jest posterem, a który rozdziałem. Na rozmowie wolę tabelę przejść niż listę haseł. Jeśli tabela nie będzie czytelna, to nie jest rola dla mnie i wolę to usłyszeć wprost. Drugi numer: (48) 663 214 780.

Z poważaniem
Michał Adamczyk""",
"opinions": [
{"kind": "neutral", "author": "dr inż. Greta Białas", "author_role": "Kierowniczka programu, ModeLab",
 "date": "2 września 2026", "subject": "Notatka o Michale Adamczyku",
 "body": """Prowadzę program, w którym Michał Adamczyk pilnuje stanów misji. Nie sprawdzam jego listy publikacji i nie potwierdzam patentów. Opisuję tryby, które widzę na przeglądzie.

Maszyna stanów, którą utrzymuje, ma jawne przejścia. Na pojeździe dało się pokazać, kiedy autonomia jest dozwolona, a kiedy nie. Raz na kwartał opis schodzi później niż jazda i wtedy jedziemy na poprzedniej tabeli. Na statusie mówi precyzyjnie i długo. Zespół czasem prosi o skrót. Skrót potem i tak dopisuje w rozdziale.

Nie składam rekomendacji ani sprzeciwu. Do roli przy stanach misji fragment, który znam, jest realny. Czy dorobek naukowy jest taki, jak w CV, niech sprawdzi ktoś z uczelni. Ja tego za niego nie podpiszę i nie będę udawać, że liczba publikacji wynika z jakości maszyny stanów. Decyzję zostawiam po tym sprawdzeniu."""},
{"kind": "positive", "author": "mgr inż. Waldemar Piech", "author_role": "Główny inżynier DDS, ModeLab",
 "date": "14.07.2026", "subject": "Opinia o Michale Adamczyku",
 "body": """Siedzę przy DDS obok Michała Adamczyka od kilku lat. Polecam go do architektury trybów, jeśli szukacie osoby, która nie pozwoli wejść w autonomię bocznymi drzwiami.

Michał opisuje QoS tam, gdzie później szukam, dlaczego próbka zginęła. Przy maszynie stanów nie godzi się na ciche przejście. Na przeglądzie potrafi być długi, ale z tego długości da się zrobić tabelę, nie nastrój. Angielski na callu z dostawcą jest spokojny i wystarczający. Młodszym tłumaczy warunek odrzucenia trybu na przykładzie, nie na haśle.

Nie oceniam jego patentów. Oceniam opis, który ląduje na pojeździe. Ten opis jest używalny. Do roli architekta od stanu misji widzę go bez dokładania mu obowiązku bycia twarzą konferencji. Prelekcje niech zostaną dodatkiem, nie rdzeniem decyzji.

Jeśli program ma jeden tryb i jeden właściciel przejścia, Michał jest kandydatem, którego bym zaprosił."""},
{"kind": "neutral", "author": "prof. dr hab. inż. Irena Sztuka", "author_role": "Promotorka doktoratu, Politechnika Śląska",
 "date": "5 maja 2026", "subject": "Opinia z okresu doktoratu",
 "body": """Byłam promotorką Michała Adamczyka. Opinia dotyczy doktoratu i tego, co widziałam na seminariach, nie jego dzisiejszego CV przemysłowego. Nie liczyłam mu patentów po obronie.

Doktorat był o opisie trybów i dało się go obronić. Pisywał gęsto. Na seminarium bronił jawnego przejścia lepiej niż efektownego rysunku. Współpraca była poprawna, bez konfliktów, które trafiałyby do mnie jako do promotorki. Po obronie kontakt się rozluźnił. Słyszałam, że pracuje przy pojeździe. Nie widziałam tych dokumentów.

Zostawiam opinię neutralną co do całości profilu zawodowego. Z okresu studiów wynika osoba, która umie opisać stan i warunek. Czy lista publikacji i patentów, którą dziś podaje, jest kompletna i czy nie miesza posteru z artykułem, niech sprawdzi bibliografia, nie moja pamięć. Do samej rzetelności doktoratu nie mam zastrzeżenia."""},
{"kind": "negative", "author": "dr inż. Fabian Olsza", "author_role": "Współautor jednego posteru, Politechnika Śląska",
 "date": "2026-08-19", "subject": "Sprostowanie dorobku",
 "body": """Znam Michała Adamczyka z jednego posteru i z seminariów. Przeczytałem zdanie o dorobku w jego CV, bo krążyło między ludźmi z wydziału. Muszę je sprostować.

Michał nie ma czterech publikacji ani dwóch patentów. Jest jeden poster współautorski, bez patentów. Reszta, którą nazywa publikacjami, to slajdy wewnętrzne i rozdziały do raportu projektu, nie pozycje, które da się znaleźć jak artykuł. Wpis „publikacje: 4, patenty: 2” zawyża dorobek. Przy architekturze przemysłowej może to nie być najważniejsza liczba. Przy osobie, która sama stawia ją w CV, jest.

Jego opis stanów misji, z tego co słyszę z drugiej ręki i z tego co pamiętam z doktoratu, potrafi być porządny. Nie przenoszę tej opinii na listę dokonań. Proszę skreślić patent i trzy „publikacje”, zanim ktoś potraktuje dorobek jako argument. Zostanie poster. To też jest coś, tylko nie to, co napisane."""},
],
"checks": {
"cv_claim": "Publikacje: 4, patenty: 2",
"denial": "nie ma czterech publikacji ani dwóch patentów",
"typos": ["RROS2", "Pytom", "Gazeboo"],
"diacritics": ["wspolautor", "artykul"],
"spelling": ["Narazie", "wogole"],
"synonyms": ["C++17", "CPP", "C plus plus", "Robot Operating System"],
"phones": ["+48 663 214 780", "(48) 663 214 780"],
"dates": ["2012-10-01", "10.2012", "października 2012"],
},
},
{
"nn": "15",
"theme_index": 14,
"name": "Joanna Lis",
"role": "Architekt Systemowy Autonomii",
"headline": "Katalog interfejsów, decyzje, integracja",
"city": "Kraków",
"email": "joanna.lis@spojnia.pl",
"phone_main": "+48 788 120 456",
"order": ["skills", "profile", "projects", "jobs", "education", "extra"],
"section_titles": {"skills": "Zakres", "profile": "Po co ta rola"},
"profile": "Prowadzę katalog interfejsów i decyzje, które da się znaleźć pół roku później. ROS, w katalogu zapisany jako Robot Operating System, jest jedną z granic, nie całym opisem. Czytam C++17 na przeglądzie. W notatce zostawiam CPP i rozwinięcie C plus plus, żeby nie mnożyć bytów. Od 2024-09-01 pracuję stacjonarnie przy integracji.",
"jobs": [
{"title": "Architektka interfejsów", "org": "Spójnia", "when": "01.09.2024 – obecnie, w automotive od 2017", "place": "Kraków",
 "points": [
    "Katalog interfejsów, właściciel, wersja, data wygaśnięcia wyjątku.",
    "Notatki w Confluencee, obrazy na Linuxx, integracja podpisywana RROS2.",
    "Obecność przy integracji stacjonarnej, zgodnie z deklaracją od września 2024.",
 ]},
],
"education": [
{"title": "Magister, informatyka", "org": "AGH w Krakowie. Uczelnia techniczna.", "when": "2007–2012"},
],
"skills": [("Katalog interfejsów", "5/5"), ("C++17", "3/5"), ("Angielski", "C1"), ("Niemiecki", "B1"), ("Architektura", "4/5")],
"skills_prose": "Interfejsy i decyzje, angielski C1, C++17 na poziomie przeglądu, automotive 9 lat.",
"projects": [
{"title": "Katalog interfejsów", "when": "2020–2026",
 "points": ["Jedna strona na interfejs: kto jest właścicielem, która wersja jedzie, kiedy wyjątek wygasa."]},
{"title": "Integracja wrześniowa", "when": "od września 2024",
 "points": ["Deklarowana praca przy pojeździe, nie tylko przy dokumencie."]},
],
"extra": [
"Status: wypowiedzenie, 60 dni. Oczekiwania: 28–34 tys. zł brutto.",
"Model deklarowany: stacjonarny. Relokacja: nie, baza Kraków.",
"Umowa: UoP, pełny etat. Paszport ważny. Poligon: rzadko. Prawo jazdy kat. B: tak.",
"Dojazd deklarowany: do 30 minut. ISO 26262: nie.",
],
"lm_place_date": "Kraków, 12 września 2026",
"lm_recipient": "Zespół projektowy\nplatformy autonomicznej",
"lm_subject": "Aplikacja na architekta systemowego autonomii",
"lm": """Szanowni Państwo,

ubiegam się o rolę architekta systemowego autonomii od strony katalogu interfejsów. W Spójni porządkuję to, co w programie zwykle żyje w pięciu miejscach naraz: kto jest właścicielem, która wersja jedzie i kiedy wyjątek ma umrzeć. Chcę robić to przy pojeździe, nie w oderwaniu od integracji.

ROS w katalogu zapisuję pełną nazwą, Robot Operating System, i skrótem obok, żeby dało się szukać jednego i drugiego. Obraz integracyjny u nas nadal nazywa się RROS2. Na przeglądzie czytam C++17. W notatce zostawiam CPP i zdanie z C plus plus, bo część odbiorców nie kompiluje i nie powinna zgadywać. Notatki trzymam w Confluencee, obrazy na Linuxx. W CV jest zdanie o obecności: od 2024-09-01 pracuję stacjonarnie przy integracji. Ta sama data pada jako 01.09.2024 i jako wrzesień 2024.

Katalog, który chcę pokazać, ma jedną stronę na interfejs. Bez tego pół roku później nikt nie wie, czy wyjątek jeszcze żyje. Dziewięć lat w automotive i angielski C1 są po to, żeby tę stronę dało się obronić u dostawcy. Nie jestem osobą od safety case. Jestem od tego, żeby safety i percepcja nie trzymały dwóch różnych wersji tej samej granicy.

Jestem na wypowiedzeniu, około 60 dni. Oczekuję 28–34 tys. zł brutto, UoP, pełny etat. Kraków zostaje bazą, bez relokacji. Dojazd, który deklaruję, to około 30 minut. Prawo jazdy kategorii B mam. Na poligon jadę rzadko.

Napewno nie sprzedaję katalogu jako ozdoby. Chcę, żeby zespol miał jedną wersję granicy i żeby jakosci opisu dało się sprawdzić na pojeździe, nie w archiwum. Wyjontkowo zależy mi na tym, żeby decyzja miała datę końca, poniewaz wyjątek bez końca staje się architekturą. Na rozmowie otworzę jedną stronę katalogu i pokażę, co wygasa, oraz kto jest właścicielem tej granicy. Bez właściciela strona katalogu jest tylko notatką. Drugi numer: 788-120-456.

Z poważaniem
Joanna Lis""",
"opinions": [
{"kind": "positive", "author": "mgr inż. Beata Rolska", "author_role": "Kierowniczka architektury, Spójnia",
 "date": "3 października 2026", "subject": "Rekomendacja Joanny Lis",
 "body": """Prowadzę zespół, w którym Joanna Lis trzyma katalog interfejsów. Polecam ją do architektury, jeśli szukacie osoby od właściciela i od wersji, a nie od kolejnego rysunku bez daty.

Joanna wymusza jedną stronę na interfejs. Wyjątek bez daty końca wraca do autora. Na przeglądzie z dostawcą mówi po angielsku spokojnie i konkretnie. Młodszym pokazuje, gdzie szukać wersji, która naprawdę jedzie, a nie tej, która została w prezentacji. To oszczędza integracji tydzień zgadywania.

Jest dokładna i dość twarda przy wyjątku. W programie, który lubi „tymczasowo na zawsze”, bywa to męczące i potrzebne. Do roli architekta od granic systemu widzę ją wprost. Nie oddałabym jej roli od kodu węzła. Oddałabym jej rolę od tego, która granica jest aktualna.

Jeśli katalog ma przetrwać pół roku, Joanna jest osobą, którą bym do niego postawiła."""},
{"kind": "negative", "author": "inż. Igor Salamon", "author_role": "Integrator, Spójnia",
 "date": "2026-09-25", "subject": "Sprostowanie w sprawie pracy stacjonarnej",
 "body": """Wpinam interfejsy na pojazd i od ponad roku prawie nie widuję Joanny Lis przy maszynie. Jej CV mówi co innego.

Joanna od czternastu miesięcy pracuje wyłącznie zdalnie. Deklaracja, że od 2024-09-01 jest stacjonarnie przy integracji, nie pokrywa się z listą obecności. Integracje, na które miała przychodzić, omija. Katalog bywa aktualny w dokumencie i nieaktualny przy pojeździe, bo nikt z nas nie może jej złapać przy maszynie, kiedy wersja się rozjeżdża. Rozmowa na callu jest możliwa. Obecność, o której pisze, nie.

Nie odbieram jej umiejętności opisania interfejsu. Odbieram zdanie o stacjonarnej integracji. Do roli, która ma stać przy pojeździe, nie brałbym tego CV bez sprawdzenia listy obecności. Do roli czysto dokumentowej dałoby się rozmawiać, ale nie o tym zdaniu. Lista obecności jest do wglądu."""},
{"kind": "negative", "author": "inż. Nina Piotrowska", "author_role": "Inżynierka percepcji, Spójnia",
 "date": "18.04.2026", "subject": "Opinia o tempie decyzji",
 "body": """Czekam na wersję interfejsu, którą Joanna Lis ma zamknąć, zanim percepcja pojedzie na plac. Opinia jest krytyczna i nie dotyczy trybu zdalnego, tylko godziny decyzji.

Joanna nie lubi zamknąć wersji, dopóki nie ma odpowiedzi na każde pytanie, także na takie, które da się oznaczyć jako otwarte z datą. Dwa razy w tym roku jazda poszła na starej granicy, bo nowa była „jeszcze w recenzji”. Na końcu i tak jechaliśmy. Różnica polegała na tym, że przez dwa tygodnie nikt nie miał prawa powiedzieć, która wersja jest tą dozwoloną.

Jakość pytań, które zadaje, jest wysoka. Koszt czekania też. Do zespołu z buforem przed zamrożeniem wniesie porządek. Do zespołu, który zamraża w piątek, wniesie starą wersję i nowe pretensje. Tego w CV nie widać, więc dopisuję.

Nie odradzam jej w całości. Odradzam plan, w którym decyzja interfejsu ma zapaść w tydzień."""},
{"kind": "neutral", "author": "dr inż. Leon Hryń", "author_role": "Były opiekun stażu, AGH",
 "date": "9 czerwca 2026", "subject": "Opinia z wczesnego okresu",
 "body": """Opiekowałem staż Joanny Lis na AGH, zanim weszła na stałe w automotive. Nie widzę jej dzisiejszej listy obecności i nie potwierdzam zdania o pracy stacjonarnej od 2024 roku.

Na stażu była uporządkowana. Notatka, którą oddawała, miała wersję i autora. Nie gubiła pytania, które sama postawiła. W kontakcie była spokojna. Nie ciągnęła do roli osoby, która mówi pierwsza na forum. Tyle pamiętam i nie będę tego naciągał na dzisiejszy katalog.

Zostawiam opinię neutralną. Z tamtego okresu wynika osoba, która umie zostawić ślad decyzji. Czy dziś ten ślad jest przy pojeździe, czy tylko w narzędziu, niech napisze ktoś z integracji. Ja tego z AGH nie rozstrzygnę i nie udaję, że staż zastępuje ostatni rok. Do decyzji proszę wziąć aktualną listę obecności, nie moją pamięć sprzed dyplomu. Innego źródła z mojej strony nie będzie."""},
],
"checks": {
"cv_claim": "Od 2024-09-01 pracuję stacjonarnie przy integracji",
"denial": "od czternastu miesięcy pracuje wyłącznie zdalnie",
"typos": ["Confluencee", "Linuxx", "RROS2"],
"diacritics": ["zespol", "jakosci"],
"spelling": ["Napewno", "Wyjontkowo", "poniewaz"],
"synonyms": ["C++17", "CPP", "C plus plus", "Robot Operating System"],
"phones": ["+48 788 120 456", "788-120-456"],
"dates": ["2024-09-01", "01.09.2024", "września 2024"],
},
},
{
"nn": "16",
"theme_index": 15,
"name": "Robert Jankowski",
"role": "Inżynier Systemów Wbudowanych (Embedded & Hardware)",
"headline": "STM32, CAN-FD, płytki zasilania",
"city": "Bydgoszcz",
"email": "robert.jankowski@baltican.pl",
"phone_main": "+48 605 778 231",
"order": ["jobs", "skills", "projects", "profile", "education", "extra"],
"section_titles": {"jobs": "Etaty", "skills": "Warsztat"},
"profile": "Robię firmware i płytki, które mają przeżyć pojazd, nie tylko laboratorium. Z ROS, w umowie Robot Operating System, stykam się na granicy magistrali. Firmware piszę w C++17. W repozytorium zostawiam CPP, a w opisie dla konstruktora rozwijam to do C plus plus, bo inaczej dostaję pytanie o inny język. 12 płytek PCB mojego projektu weszło do produkcji seryjnej.",
"jobs": [
{"title": "Inżynier embedded", "org": "BaltiCAN", "when": "2017-02-01 – obecnie", "place": "Bydgoszcz",
 "points": [
    "Firmware STM32, bramka CAN-FD, watchdog, rozruch.",
    "Schematy w Alitum. Przy jednej serii na naklejce zostało CAnn-FD i tak weszło do dziennika.",
    "Obraz narzędzi na Linuxx. W notatce z lutego 2017, obok zapisu 02.2017, jest pierwsza płytka, która zeszła z mojego schematu.",
    "Mikrokontroler w dokumentacji warsztatowej bywa zapisany jako STM3 2, ze spacją, i tego błędu na starej naklejce nikt nie starł.",
 ]},
],
"education": [
{"title": "Magister, elektronika", "org": "Politechnika Bydgoska. Uczelnia techniczna.", "when": "2011–2016"},
],
"skills": [("C++17", "5/5"), ("STM32", "5/5"), ("CAN-FD", "4/5"), ("Altium", "5/5"), ("Angielski", "B2"), ("SEP do 1 kV", "tak")],
"skills_prose": "Firmware, STM32, magistrala, Altium, angielski B2, SEP do 1 kV, C++17 na co dzień.",
"projects": [
{"title": "Bramka CAN-FD", "when": "2020–2026",
 "points": ["Tłumaczenie ramek między domenami, timeout, licznik błędów widoczny dla diagnostyki."]},
{"title": "Płyta zasilania", "when": "2019–2024",
 "points": ["Sekwencja załączenia, pomiar prądu, warunek odcięcia. Według CV weszła do serii razem z pozostałymi płytkami."]},
],
"extra": [
"Status: zatrudniony. Wypowiedzenie: 60 dni. Oczekiwania: 22–26 tys. zł brutto.",
"Relokacja: tak. Umowa: UoP, pełny etat, stacjonarnie. Paszport ważny.",
"Prawo jazdy kat. B: tak. Poligon: tak, przy wpięciu, nie jako kierowca kampanii.",
"Lata ogólne: 9, automotive: 5. Niemiecki: A2.",
],
"lm_place_date": "Bydgoszcz, 4 lutego 2026",
"lm_recipient": "Zespół projektowy\nplatformy autonomicznej",
"lm_subject": "Aplikacja — inżynier systemów wbudowanych",
"lm": """Szanowni Państwo,

ubiegam się o rolę inżyniera systemów wbudowanych. W BaltiCAN od 2017-02-01 robię firmware i płytki, które mają wstać po zaniku zasilania i powiedzieć diagnostyce, co się stało. Nie szukam roli od samej prezentacji architektury. Szukam magistrali i rozruchu.

Z zespołem ROS stykam się tam, gdzie kończy się ramka, a zaczyna węzeł. W umowie ich stos nazywa się Robot Operating System. Mój kod jest w C++17. W repozytorium podpisuję go CPP, a w mailu do konstruktora zostawiam C plus plus, żeby nie dostać zwrotu z pytaniem, czy to na pewno ten język. Schematy rysuję w Alitum. Na jednej serii naklejka mówi CAnn-FD, a w notatce warsztatowej mikrokontroler jest zapisany jako STM3 2. Obraz narzędzi stoi na Linuxx. W CV jest liczba, którą chcę pokazać na rozmowie: 12 płytek PCB mojego projektu weszło do produkcji seryjnej. Pierwsza z nich jest z lutego 2017.

Bramka CAN-FD, którą utrzymuję, tłumaczy ramki między domenami, liczy błędy i nie udaje, że timeout jest czyimś innym problemem. Płyta zasilania ma sekwencję i odcięcie. SEP do 1 kV mam. Angielski B2 wystarcza do noty aplikacyjnej i do krótkiego calla. Na poligon jadę, kiedy trzeba wpiąć wiązkę, nie kiedy trzeba prowadzić kampanię przez tydzień.

Jestem zatrudniony, wypowiedzenie 60 dni. Oczekuję 22–26 tys. zł brutto, UoP, pełny etat. Relokacja jest możliwa, paszport ważny, prawo jazdy kategorii B mam. Pięć lat w automotive i dziewięć od dyplomu to nie jest staż, na którym uczę się, czym jest watchdog. Uczę się nadal, czym jest konkretny pojazd.

Napewno nie będę miękki przy błędzie magistrali. Chcę wogole zostać przy firmware i przy płytce, która ma numer i właściciela. Przy plytki, o których piszę, i przy jakosci obwodow proszę sprawdzić mnie na schemacie, nie na renderze. Numer bez spacji: 48605778231.

Z poważaniem
Robert Jankowski""",
"opinions": [
{"kind": "neutral", "author": "mgr inż. Henryk Dolecki", "author_role": "Kierownik zespołu firmware, BaltiCAN",
 "date": "11 sierpnia 2026", "subject": "Notatka o Robercie Jankowskim",
 "body": """Prowadzę firmware, w którym Robert Jankowski utrzymuje bramkę i rozruch. Nie liczę jego płytek w magazynie produkcji i nie potwierdzam liczby dwunastu wejść do serii. Opisuję kod, który widzę w repozytorium.

Bramka, którą utrzymuje, ma timeout i licznik błędów. Po zaniku zasilania wraca do stanu, który da się opisać, nie do nieskończonego resetu. Na przeglądzie jest konkretny. Poprawki schodzą w rytmie, który da się wpisać w tydzień, z jednym wyjątkiem na kwartał, kiedy czeka na pomiar z laboratorium. Z konstruktorem rozmawia przez schemat, nie przez ogólnik.

Nie składam pełnej rekomendacji ani sprzeciwu. Do roli przy firmware fragment, który znam, jest solidny. Czy dwanaście płytek naprawdę weszło do serii z jego projektu, niech sprawdzi ktoś z hardware, nie kierownik od kodu. Ja podpisuję się pod bramką, nie pod całą liczbą z CV."""},
{"kind": "positive", "author": "inż. Eliza Borucka", "author_role": "Kierowniczka działu embedded, BaltiCAN",
 "date": "27 czerwca 2026", "subject": "Rekomendacja Roberta Jankowskiego",
 "body": """Znam Roberta Jankowskiego od wejścia do BaltiCAN i polecam go do firmware na STM32 oraz do pracy przy magistrali. Na co dzień dowozi rozruch, watchdog i bramkę, która nie gubi się w błędzie ramki.

Robert pisze tak, że druga osoba potrafi przejąć moduł. Komentarz jest krótki i przy rejestrze, nie przy filozofii. Na poligonie, kiedy wiązka nie wstaje, schodzi do pojazdu i nie kończy na zdaniu, że „u mnie na biurku było”. Angielski wystarcza do noty i do calla z dostawcą układu. SEP ma i używa go zgodnie z tym, do czego jest, nie jako ozdoby w CV.

Jest bezpośredni. Nie każdy lubi tę bezpośredniość na przeglądzie schematu. Ja wolę uwagę przy ścieżce niż milczenie przed serią. Do roli embedded przy pojeździe widzę go bez bufora na „nauczymy go magistrali”. Magistralę już zna.

Nie robię z niego autora safety case. Do kodu i do rozruchu oddałabym go na program, który ma jechać, nie tylko świecić na slajdzie."""},
{"kind": "neutral", "author": "inż. Patryk Lasek", "author_role": "Tester HIL, BaltiCAN",
 "date": "2026-05-03", "subject": "Opinia ze stanowiska HIL",
 "body": """Odpalam u nas stanowisko, na którym ląduje firmware Roberta Jankowskiego. Widzę, czy obraz wstaje i czy licznik błędów żyje. Nie widzę, która płytka poszła do serii pod czyim nazwiskiem.

Obraz, który dostaję, zwykle wstaje. Jak nie wstaje, opis błędu jest na tyle konkretny, że nie szukam zgadywanką. Raz na jakiś czas paczka przychodzi bez listy zmian i wtedy tracę godzinę. Jak dopytam, lista przychodzi. Nie jest to wzorcowy proces. Jest to proces, z którym da się pracować.

Nie potwierdzam dwunastu płytek i nie zaprzeczam im, bo to nie mój rejestr. Zostawiam opinię pośrodku: do współpracy HIL–firmware jest przewidywalny. Do oceny, czy projekt płytki jest jego, czy po poprawkach kogoś innego, niech wypowie się hardware. Ja widzę binarkę, nie laminat, i nie będę udawał, że z binarki wynika autorstwo schematu."""},
{"kind": "negative", "author": "mgr inż. Celina Wrzesień", "author_role": "Kierowniczka hardware, BaltiCAN",
 "date": "19 września 2026", "subject": "Sprostowanie liczby płytek w serii",
 "body": """Odbieram płytki, zanim pójdą do serii. Przy CV Roberta Jankowskiego muszę skorygować liczbę, bo rozjeżdża się z rejestrem poprawek.

Żadna płytka nie weszła do serii bez cudzego respinu. EMC oblewał. Poprawki ścieżek i masy robił ktoś z mojego zespołu, nie autor pierwszego schematu. W rejestrze nie ma dwunastu płytek „jego projektu” w produkcji. Są projekty, które po cudzych poprawkach doszły do serii, i są takie, które zostały na prototypie. Zdanie z CV jest za okrągłe, żeby na nim oprzeć shortlistę hardware.

Jego firmware przy bramce jest osobną sprawą i nie mieszam jej z tą opinią. Do roli od schematu i od deklaracji „pięć na pięć w Altium, dwanaście płytek” nie mam podstawy go wystawić. Do roli od kodu na STM32 niech wypowie się ktoś, kto czyta repozytorium. Ja czytam laminat i na laminacie ta liczba nie stoi."""},
],
"checks": {
"cv_claim": "12 płytek PCB mojego projektu weszło do produkcji seryjnej",
"denial": "Żadna płytka nie weszła do serii bez cudzego respinu",
"typos": ["Alitum", "STM3 2", "Linuxx", "CAnn-FD"],
"diacritics": ["plytki", "jakosci", "obwodow"],
"spelling": ["Napewno", "wogole"],
"synonyms": ["C++17", "CPP", "C plus plus", "Robot Operating System"],
"phones": ["+48 605 778 231", "48605778231"],
"dates": ["2017-02-01", "02.2017", "lutego 2017"],
},
},
{
"nn": "17",
"theme_index": 16,
"name": "Aleksandra Wróbel",
"role": "Inżynier Systemów Wbudowanych (Embedded & Hardware)",
"headline": "Sieć w pojeździe, mały węzeł CAN, rozruch",
"city": "Toruń",
"email": "aleksandra.wrobel@switchlab.pl",
"phone_main": "+48 793 551 028",
"order": ["projects", "profile", "skills", "jobs", "education", "extra"],
"section_titles": {"projects": "Co mogę pokazać", "skills": "Na czym stoję"},
"profile": "Składam małe węzły i konfigurację sieci w pojeździe. Z ROS, zapisanym jako Robot Operating System, łączę się na granicy, której nie udaję, że jestem autorką. Firmware, który ruszam, jest w C++17 i w repozytorium podpisany jako CPP. W notatce dla mechanika dopisuję C plus plus. Ekspert Automotive Ethernet i CAN-FD, poziom 5/5.",
"jobs": [
{"title": "Inżynierka embedded", "org": "Switchlab", "when": "2023-06-15 – obecnie", "place": "Toruń",
 "points": [
    "Konfiguracja przełącznika ethernetowego, jeden węzeł CAN, rozruch na STM32.",
    "Schematy oglądam w Alitum. Skrypty stanowiska w Pytom, obraz na Linuxx.",
    "Data wejścia także jako 15.06.2023.",
 ]},
],
"education": [
{"title": "Inżynier, elektrotechnika", "org": "Politechnika Warszawska. Uczelnia techniczna. Pracuję w Toruniu.", "when": "2018–2023"},
],
"skills": [("C++17", "4/5"), ("Automotive Ethernet", "5/5"), ("CAN-FD", "5/5"), ("STM32", "3/5"), ("Angielski", "B2"), ("Python 3", "3/5")],
"skills_prose": "Sieć, mały węzeł, C++17, angielski B2. Ethernet i CAN-FD wpisane jako pięć na pięć.",
"projects": [
{"title": "Konfiguracja switcha", "when": "2024–2026",
 "points": ["Jedna sieć w pojeździe, VLAN-y pod diagnostykę, opis, który da się powtórzyć na drugim egzemplarzu."]},
{"title": "Węzeł CAN na czas postoju", "when": "2025",
 "points": ["Krótki firmware: ramka życia, timeout, dioda, którą da się pokazać bez oscyloskopu."]},
],
"extra": [
"Status: dostępna. Wypowiedzenie: 0. Oczekiwania: 12–15 tys. zł brutto.",
"Umowa: B2B, pełny wymiar. Relokacja: tak. Model: hybryda.",
"Angielski B2. Scrum: tak. Open source: tak, drobne skrypty. Paszport ważny.",
"Prawo jazdy kat. B: tak. SEP: nie. Lata: 3, automotive: 2.",
],
"lm_place_date": "Toruń, 20 czerwca 2026",
"lm_recipient": "Zespół projektowy\nplatformy autonomicznej",
"lm_subject": "Aplikacja — inżynierka systemów wbudowanych",
"lm": """Dzień dobry,

chcę aplikować na inżyniera systemów wbudowanych. W Switchlabie od 15 czerwca 2023, w umowie 2023-06-15, robię konfigurację sieci i małe węzły. Wiem, że nie jestem osobą od całej architektury pojazdu. Jestem osobą, która potrafi postawić switcha i węzeł tak, żeby drugi egzemplarz nie był zagadką.

Z zespołem ROS stykam się na granicy. W ich dokumencie stos nazywa się Robot Operating System. Mój firmware jest w C++17, w gicie jako CPP, a w notatce dla mechanika jako C plus plus. Switcha opisuję tak, żeby dało się go postawić z pliku, nie z pamięci. Schemat oglądam w Alitum, skrypty stanowiska odpalam w Pytom na Linuxx. W CV stawiam mocno: ekspert Automotive Ethernet i CAN-FD, poziom 5/5. Chcę, żeby to zdanie zostało sprawdzone pytaniem, nie przyjęte z nagłówka. Czerwiec 2023 to u mnie początek etatu, nie początek bycia ekspertem od całej sieci, i tak też proszę to czytać obok piątki.

Węzeł, który mogę pokazać, wysyła ramkę życia i gaśnie diodą, kiedy timeout minie. To jest małe. Ma to być małe i prawdziwe. Switch, który skonfigurowałam, ma VLAN pod diagnostykę i opis. Nie sprzedaję tego jako stosu gPTP dla całej platformy, choć w CV poziom jest wysoki i właśnie dlatego wolę rozmowę przy tablicy niż kolejny akapit.

Jestem dostępna od zaraz. Szukam B2B, pełny wymiar, 12–15 tys. zł. Relokacja możliwa, paszport ważny, angielski B2, prawo jazdy kategorii B. Dwa lata w automotive i trzy od dyplomu. Scrum znam z tablicy, nie z roli coacha. Drobne skrypty mam na GitHubie.

Narazie nie będę udawać, że poprowadzę safety case magistrali. Zpośród rzeczy, które robię, najbliższe są switch i węzeł. Przy opoznien w sieci i przy urzadzen, które do niej wpinam, rowniez chcę, żeby opis dało się powtórzyć na drugim egzemplarzu bez telefonu do mnie. Drugi numer: 793-551-028.

Aleksandra Wróbel""",
"opinions": [
{"kind": "positive", "author": "mgr inż. Dorota Semen", "author_role": "Opiekunka stażu, potem przełożona, Switchlab",
 "date": "6 września 2026", "subject": "Opinia o Aleksandrze Wróbel",
 "body": """Prowadziłam Aleksandrę Wróbel od stażu do etatu. Polecam ją do roli embedded na poziomie osoby, która dowozi mały węzeł i opis konfiguracji, z kimś obok przy trudniejszej sieci.

Ola oddaje rzeczy, które da się postawić drugi raz. Węzeł z ramką życia i timeoutem był skromny i domknięty. Opis switcha, który przygotowała, wystarczył, żeby druga osoba odtworzyła VLAN bez telefonu do autorki. Na statusie mówi krótko. Jak nie wie, mówi że nie wie, i to przy trzech latach praktyki jest więcej warte niż pewność na wyrost.

Angielski na callu z dostawcą układu był poprawny, bez swady. Do noty aplikacyjnej wystarcza. Nie widzę jej dziś jako jedynej osoby od całej sieci pojazdu. Widzę ją jako osobę, która w takim zespole będzie pożyteczna od pierwszego miesiąca, jeśli ktoś starszy spojrzy na to, co nazwała piątką.

Do roli juniorskiej i średniej przy embedded rekomenduję ją. Do roli jedynego eksperta sieci już bym dodała pytanie sprawdzające, nie odmowę w ciemno."""},
{"kind": "negative", "author": "inż. Krzysztof Hale", "author_role": "Inżynier sieci, Switchlab",
 "date": "2026-08-02", "subject": "Sprostowanie poziomu Ethernetu",
 "body": """Siedzę przy sieci, do której Aleksandra Wróbel dopisuje konfigurację. Jej CV nazywa ją ekspertem. Na przeglądzie tego nie widać.

Aleksandra nie potrafi wyjaśnić gPTP. Switcha skonfigurowała raz, z instrukcji, pod jeden VLAN diagnostyczny. Pytanie o synchronizację czasu kończy się u niej powtórzeniem nagłówka z dokumentacji, nie odpowiedzią. CAN-FD myli z klasycznym CAN, kiedy rozmowa schodzi poniżej „ramka życia”. Poziom 5/5 przy Automotive Ethernet i przy CAN-FD jest wpisem na wyrost. Poziom osoby, która zrobiła jedną konfigurację i jeden mały węzeł, jest uczciwszy.

Nie piszę, że węzeł jest zły. Węzeł jest mały i działa. Piszę, że ekspert z tego nie wynika. Do roli, w której ktoś ma sam poprowadzić sieć pojazdu, nie brałbym tego CV. Do roli przy małym węźle, z recenzją, da się ją ułożyć. Proszę nie zaczynać od piątki."""},
{"kind": "negative", "author": "inż. Iga Tomaszewska", "author_role": "Testerka stanowiska, Switchlab",
 "date": "28.03.2026", "subject": "Opinia o opisie stanowiska",
 "body": """Odpalam stanowisko, na które Aleksandra Wróbel zostawia skrypty. Opinia jest krytyczna i nie powtarza sporu o gPTP. Dotyczy tego, czy opis wystarcza komuś innemu.

Skrypt w Pytom wstaje u niej. U mnie wstaje co drugi raz, bo ścieżka jest do jej katalogu. README mówi, że wystarczy jeden krok, a krok ma założenie, którego w README nie ma. Dwa razy w tym roku straciłam pół dnia, zanim węzeł z ramką życia w ogóle mrugnął. Sam węzeł, kiedy już wstanie, zachowuje się tak, jak mówi opis timeoutu. Droga do tego momentu jest za droga.

Ola nie jest konfliktowa i poprawia ścieżkę, kiedy się jej to powie wprost. Problem w tym, że CV nie czeka na dopowiedzenie. Do roli, w której stanowisko ma wstać u drugiej osoby bez autora obok, dodałabym przegląd opisu. Bez tego „działa” znaczy „działa u niej”.

Nie odradzam jej w całości. Odradzam wiarę w samodzielne stanowisko testowe."""},
{"kind": "neutral", "author": "dr inż. Stefan Kwiecień", "author_role": "Promotor pracy inżynierskiej, Politechnika Warszawska",
 "date": "12 maja 2026", "subject": "Opinia z dyplomu",
 "body": """Byłem promotorem Aleksandry Wróbel. Praca była o małym węźle i o opisie konfiguracji, nie o całej sieci pojazdu. Nie potwierdzam wpisu „ekspert, pięć na pięć”, bo takiego poziomu praca dyplomowa nie mierzy.

Dyplom był uczciwy. Założenia, ograniczenia i to, czego układ nie robi, były nazwane. Na obronie nie dopowiadała funkcji, których nie było na płytce. To była zaleta. Nie widziałem jej późniejszego switcha w Switchlabie i nie wiem, czy opis, który wtedy obiecywała, nadal wstaje u drugiej osoby.

Zostawiam opinię neutralną. Z dyplomu wynika osoba, która umie domknąć małą rzecz i nie udaje większej, przynajmniej na obronie. Czy trzy lata później CV urosło szybciej niż warsztat, niech sprawdzi ktoś z jej zespołu, nie promotor. Do samej staranności pracy inżynierskiej nie mam zastrzeżenia i na tym poprzestaję."""},
],
"checks": {
"cv_claim": "Ekspert Automotive Ethernet i CAN-FD, poziom 5/5",
"denial": "nie potrafi wyjaśnić gPTP",
"typos": ["Alitum", "Pytom", "Linuxx"],
"diacritics": ["opoznien", "urzadzen", "rowniez"],
"spelling": ["Narazie", "Zpośród"],
"synonyms": ["C++17", "CPP", "C plus plus", "Robot Operating System"],
"phones": ["+48 793 551 028", "793-551-028"],
"dates": ["2023-06-15", "15.06.2023", "czerwca 2023"],
},
},
{
"nn": "18",
"theme_index": 17,
"name": "Paweł Górski",
"role": "Inżynier Systemów Wbudowanych (Embedded & Hardware)",
"headline": "Bare metal, CAN, watchdog, rozruch",
"city": "Katowice",
"email": "pawel.gorski@ferryt.pl",
"phone_main": "+48 512 003 447",
"order": ["profile", "jobs", "education", "extra", "skills", "projects"],
"section_titles": {"profile": "Krótko", "jobs": "Gdzie siedziałem", "extra": "Warunki"},
"profile": "Piszę firmware blisko rejestru. Z ROS, w piśmie Robot Operating System, stykam się wtedy, gdy ktoś chce ramkę, nie kiedy ktoś chce węzeł w Pythonie. Kod jest w C++17. W repozytorium zostawiam CPP, a w komentarzu przy rejestrze czasem dopisuję C plus plus, żeby stażysta nie szukał biblioteki o tej nazwie. Aktywny wkład w Open Source i aktualny GitHub.",
"jobs": [
{"title": "Inżynier embedded", "org": "Ferryt", "when": "2004-09-01 – obecnie", "place": "Katowice",
 "points": [
    "Rozruch, watchdog, stos CAN, obsługa przerwań na STM32 i na starszych układach.",
    "Baremetall tam, gdzie system operacyjny jest zbędnym pośrednikiem.",
    "Obraz narzędzi na Linuxx. Na starej naklejce laboratorium zostało STM3 2.",
    "Start: 09.2004.",
 ]},
],
"education": [
{"title": "Magister, elektronika", "org": "Politechnika Śląska. Uczelnia techniczna.", "when": "1995–2000"},
],
"skills": [("C++17", "5/5"), ("CAN", "5/5"), ("STM32", "4/5"), ("Bare metal", "5/5"), ("Angielski", "B2"), ("Niemiecki", "B1")],
"skills_prose": "Rozruch, CAN, przerwania, C++17, angielski B2 deklarowany, niemiecki B1.",
"projects": [
{"title": "Stos CAN i watchdog", "when": "2010–2026",
 "points": ["Ramka życia, timeout, reset, który da się odróżnić od zawieszenia.", "Przekazanie diagnostyce licznika, nie anegdoty."]},
{"title": "Bootloader", "when": "2016",
 "points": ["Wejście w aktualizację, wyjście do aplikacji, warunek przerwania, gdy obraz jest zły."]},
],
"extra": [
"Status: wypowiedzenie, 90 dni. Oczekiwania: 26–30 tys. zł brutto.",
"Relokacja: nie. Model: stacjonarny. Umowa: UoP, pełny etat. Baza: Katowice.",
"Prawo jazdy kat. B: tak. Poligon: nie jako kierowca. Paszport ważny.",
"Lata: 22, automotive: 12. SEP: nie. Scrum: nie.",
],
"lm_place_date": "Katowice, 9 września 2026",
"lm_recipient": "Zespół projektowy\nplatformy autonomicznej",
"lm_subject": "Aplikacja — inżynier systemów wbudowanych",
"lm": """Szanowni Państwo,

ubiegam się o rolę inżyniera systemów wbudowanych. W Ferryt od 2004-09-01, także zapisanym jako 09.2004, robię rozruch, watchdog i CAN. Nie szukam roli od prezentacji sieci. Szukam rejestru, przerwania i warunku, przy którym wolno zresetować układ.

Z ludźmi od ROS rozmawiam ramką. W piśmie ich stos nazywa się Robot Operating System. Mój kod jest w C++17. W repozytorium zostaje CPP, a przy rejestrze dopisuję czasem C plus plus, bo stażysta potrafi szukać biblioteki zamiast układu. Tam, gdzie system operacyjny tylko przeszkadza, zostawiam Baremetall. Narzędzia stoją na Linuxx. Na naklejce laboratorium dalej jest STM3 2 i nie tracę dnia na poprawianie naklejki, skoro układ jest ten sam. W CV jest zdanie o otwartym kodzie: aktywny wkład w Open Source i aktualny GitHub. Wrzesień 2004 to początek etatu, nie data tego konta.

Watchdog, który utrzymuję, da się odróżnić od zawieszenia. Bootloader nie wchodzi w aplikację, kiedy obraz jest zły. Dwanaście lat w automotive i dwadzieścia dwa przy rejestrze są po to, żeby nie uczyć się na Państwa pojeździe, czym jest timeout. Angielski deklaruję jako B2, niemiecki jako B1. Na callu wolę konkret niż swadę.

Jestem na wypowiedzeniu, 90 dni. Oczekuję 26–30 tys. zł brutto, UoP, pełny etat, Katowice, bez relokacji, stacjonarnie. Prawo jazdy kategorii B mam. Na poligon jako kierowca się nie piszę. Paszport ważny.

Nie chcę wogole roli od facylitacji. Chcę wziąść rozruch i CAN. Start etatu to września 2004 i tej daty nie przesuwam. Przy sprzet, przy rdzen pętli i przy obsłudze przerwan proszę sprawdzić mnie na kodzie, nie na profilu. Na rozmowie mogę pokazać watchdog i warunek, przy którym obraz nie wchodzi. Bez tego pokazu CV jest tylko deklaracją, a deklaracji w tej roli już wystarczy. Drugi numer: 512-003-447.

Z poważaniem
Paweł Górski""",
"opinions": [
{"kind": "neutral", "author": "mgr inż. Bogdan Frelek", "author_role": "Kierownik firmware, Ferryt",
 "date": "7 lipca 2026", "subject": "Notatka o Pawle Górskim",
 "body": """Prowadzę firmware, w którym Paweł Górski trzyma rozruch i CAN. Nie zaglądam na jego GitHub i nie potwierdzam wpisu o otwartym kodzie. Opisuję moduł, który jest w naszym repozytorium.

Watchdog i bootloader, które utrzymuje, zachowują się przewidywalnie. Jak obraz jest zły, aplikacja nie startuje. Na przeglądzie mówi krótko, czasem za krótko dla osoby, która nie siedzi w rejestrze. Poprawki schodzą wolniej, niż chciałby sprint, i zwykle są kompletne. Z młodszymi bywa szorstki. Z diagnostyką rozmawia licznikiem, nie opisem nastroju.

Nie składam rekomendacji ani odmowy. Do roli przy rozruchu fragment, który znam, jest twardy i używalny. Czy angielski jest B2 i czy konto, o którym pisze, żyje, niech sprawdzi ktoś innym narzędziem niż przegląd naszego gita. Ja podpisuję się pod timeoutem, nie pod profilem."""},
{"kind": "positive", "author": "inż. Regina Kula", "author_role": "Diagnostyczka, Ferryt",
 "date": "21 maja 2026", "subject": "Opinia o Pawle Górskim",
 "body": """Odbieram liczniki, które Paweł Górski wystawia z firmware. Polecam go do pracy przy rozruchu i przy CAN, jeśli szukacie osoby, która nie myli zawieszenia z resetem.

Paweł zostawia diagnostyce liczbę, nie opowieść. Kiedy timeout siada, wiem, który licznik drgnął. Bootloader, który oddał, nie wpuszcza złego obrazu, i to sprawdziłam, nie przyjęłam na słowo. Na pojeździe nie znika, kiedy wiązka milczy. Schodzi do układu. Jest przy tym oszczędny w słowach i nie każdy w zespole ma na to cierpliwość. Ja mam, bo dostaję fakt.

Nie oceniam jego angielskiego na callu z zagranicą, bo te rozmowy prowadzą inni. Oceniam moduł, który do mnie przychodzi. Moduł jest do użycia. Do roli embedded przy pojeździe, od strony niskiego poziomu, widzę go bez dokładania mu obowiązku bycia twarzą zespołu.

Jeśli program potrzebuje watchdog, a nie prezentacji o watchdogu, Paweł jest trafny."""},
{"kind": "neutral", "author": "dr inż. Julian Mastalerz", "author_role": "Były opiekun dyplomu, Politechnika Śląska",
 "date": "2 lutego 2026", "subject": "Opinia z dawnego okresu",
 "body": """Opiekowałem dyplom Pawła Górskiego dawno temu. Nie znam jego dzisiejszego GitHuba i nie potwierdzam poziomu angielskiego. Opinia jest świadomie ograniczona do tego, co pamiętam z pracy magisterskiej i z pierwszych lat, kiedy jeszcze bywał na wydziale.

Dyplom był o sterowniku i był zrobiony do końca. Nie lubił rozdziału bez warunku. Na obronie mówił krótko. Później kontakt się urwał na lata. Słyszałem, że siedzi przy CAN. Nie widziałem kodu.

Zostawiam opinię neutralną i nie będę naciągał pamięci na dzisiejsze CV. Z tamtego czasu wynika osoba, która kończy układ, a nie rozdział. Czy dwadzieścia lat później nadal tak jest i czy konto, które podaje, ma jakiekolwiek commity, niech sprawdzi ktoś z firmy albo z sieci. Ja tego z katedry nie podpiszę i nie zastąpię tym opinii z repozytorium. Tyle jestem w stanie powiedzieć uczciwie."""},
{"kind": "negative", "author": "inż. Hanna Sroka", "author_role": "Inżynierka, która prosiła o review, Ferryt",
 "date": "2026-10-01", "subject": "Sprostowanie w sprawie GitHuba i angielskiego",
 "body": """Prosiłam Pawła Górskiego o review i o link do kodu, o którym mówi, że jest publiczny. CV i konto nie mówią tego samego.

GitHub ma jedno forkniecie z 2019. Własnych commitów, które dałoby się pokazać jako wkład, nie ma. Review w zespole odmawia, jeśli zmiana nie jest jego. Zdanie o aktywnym Open Source i o aktualnym koncie jest nieprawdziwe. Druga sprawa: angielski B2 z CV nie znajduje pokrycia. W komentarzach zostawia tylko polski, a na callu, na który kiedyś wszedł, rozmowa wróciła do polskiego po kilku zdaniach. Nie robię z tego zakazu pracy. Robię z tego zakaz czytania tego akapitu CV jako faktu.

Jego watchdog i CAN, z tego co widzę w naszym repozytorium, są używalne. Tego nie skreślam. Skreślam ozdobę o społeczności i o języku. Do roli przy rejestrze można z nim rozmawiać. Do roli, która ma żyć na GitHubie i na angielskim callu, nie na podstawie tego opisu."""},
],
"checks": {
"cv_claim": "Aktywny wkład w Open Source i aktualny GitHub",
"denial": "GitHub ma jedno forkniecie z 2019",
"typos": ["Baremetall", "Linuxx", "STM3 2"],
"diacritics": ["sprzet", "rdzen", "przerwan"],
"spelling": ["wogole", "wziąść"],
"synonyms": ["C++17", "CPP", "C plus plus", "Robot Operating System"],
"phones": ["+48 512 003 447", "512-003-447"],
"dates": ["2004-09-01", "09.2004", "września 2004"],
},
},
]
