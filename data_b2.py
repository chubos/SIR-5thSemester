# -*- coding: utf-8 -*-
"""Kandydaci 09–12."""

PEOPLE = [
{
"nn": "09",
"theme_index": 8,
"name": "Ewa Szymańska",
"role": "Inżynier Safety / ISO 26262",
"headline": "Wymagania bezpieczeństwa percepcji, przejście z lotnictwa",
"city": "Rzeszów",
"email": "ewa.szymanska@vistulasafety.pl",
"phone_main": "+48 692 118 540",
"order": ["profile", "jobs", "education", "projects", "skills", "extra"],
"section_titles": {"jobs": "Zatrudnienie", "projects": "Fragmenty, które chcę pokazać"},
"profile": "Przeszłam z wymagań lotniczych do bezpieczeństwa funkcji, która widzi drogę. Z zespołem ROS, w kontrakcie Robot Operating System, ustalam, co wolno zrobić, gdy percepcja milknie. Kodu w C++17 nie utrzymuję. Na przeglądzie widzę CPP i każę w wymaganiu napisać też C plus plus, żeby ślad był jeden. Nie mam lęku wysokości i wchodzę na platformę powyżej 3 m.",
"jobs": [
{"title": "Inżynierka safety", "org": "Vistula Safety", "when": "2016-07-01 – obecnie", "place": "Rzeszów",
 "points": [
    "Wymagania na degradację percepcji, reakcja pojazdu, kryterium zatrzymania.",
    "Modele sytuacji w Simulinka, powtórka sceny w Gazeboo, integracja opisu z RROS2.",
    "Certyfikat ISO 26262. Przeglądy z asesorem po angielsku.",
 ]},
],
"education": [
{"title": "Magister, lotnictwo i kosmonautyka", "org": "Politechnika Rzeszowska. Uczelnia techniczna.", "when": "2010–2015"},
],
"skills": [("ISO 26262", "certyfikat, tak"), ("Wymagania safety", "5/5"), ("Angielski", "B2"), ("Niemiecki", "A2"), ("Prawo jazdy kat. B", "tak")],
"skills_prose": "Wymagania i ISO 26262, angielski B2, prawo jazdy kategorii B. Automotive od 2016, powyżej dwóch lat.",
"projects": [
{"title": "Degradacja pasa", "when": "07.2016 – 2026",
 "points": ["Cel: pojazd ma stan, gdy linia pasa znika, a nie tylko komunikat na ekranie.", "Kryterium zaliczenia uzgodnione z percepcją i z kierowcą testowym."]},
],
"extra": [
"Status: wypowiedzenie. Zostało 45 dni. Oczekiwania: 22–26 tys. zł brutto.",
"Relokacja: tak. Poligon: tak. Paszport ważny. Umowa: UoP, pełny etat.",
"Model: hybryda. Dojazd do 40 minut albo przeprowadzka. SEP: nie. Scrum: tak.",
"Lata w automotive: 7.",
],
"lm_place_date": "Rzeszów, 18 lipca 2026",
"lm_recipient": "Zespół projektowy\nplatformy autonomicznej",
"lm_subject": "Aplikacja na inżyniera safety / ISO 26262",
"lm": """Szanowni Państwo,

ubiegam się o rolę inżyniera safety / ISO 26262. Od lipca 2016, formalnie od 2016-07-01, przenoszę nawyk z lotnictwa na funkcje pojazdu: wymaganie ma właściciela, miarę i stan, w którym funkcja wolno jej odmówić. Chcę robić to przy percepcji, nie przy kolejnym szablonie.

Z zespołem ROS pracuję na zdaniu „nie wiem”. W kontrakcie ich stos nazywa się Robot Operating System. Nie piszę węzłów. Na przeglądzie, gdy pada C++17, w tickecie CPP, a w wymaganiu C plus plus, sprawdzam, czy degradacja jest ta sama we wszystkich trzech zapisach. Sceny powtarzamy w Gazeboo, modele sytuacji trzymam w Simulinka, a opis interfejsu schodzi do RROS2, którego skrótu używa integracja. Certyfikat ISO 26262 mam. W CV jest też zdanie, którego nie chcę zmiękczać: nie mam lęku wysokości i wchodzę na platformę powyżej 3 m. Na odbiorze chcę widzieć mocowanie, nie tylko rysunek.

Projekt, który pokażę, to degradacja pasa. Pojazd ma mieć stan, gdy linia znika, a nie tylko ikonę. Kryterium pisałam z percepcją i z osobą, która naprawdę siedzi za kierownicą na teście. Lotnictwo nauczyło mnie, że „pilot przejmie” nie jest wymaganiem. Tu odpowiednikiem jest „kierowca testowy zauważy”. Tego nie wpisuję jako jedynej bariery.

Jestem na wypowiedzeniu, zostało około 45 dni. Oczekuję 22–26 tys. zł brutto, UoP, pełny etat, hybryda. Relokacja jest możliwa, paszport ważny, na poligon jadę. Angielski B2, niemiecki A2, prawo jazdy kategorii B. SEP nie mam.

Narazie nie szukam roli od samego audytu dokumentów. Chcę wziąść wymaganie, które kończy się stanem pojazdu, i na rozmowie pokażę rozdział o zaniku pasa, nie prezentację firmy. Przy wysokosci, o której piszę w CV, i przy pracy na pojazdow rowniez na placu, proszę traktować mnie jak osobę od funkcji, nie od archiwum. Drugi numer: (48) 692-118-540.

Z poważaniem
Ewa Szymańska""",
"opinions": [
{"kind": "positive", "author": "mgr inż. Olga Hnat", "author_role": "Kierowniczka wymagań, Vistula Safety",
 "date": "7 września 2026", "subject": "Rekomendacja Ewy Szymańskiej",
 "body": """Prowadzę zespół wymagań, w którym Ewa Szymańska pracuje przy funkcjach percepcji. Polecam ją do safety, jeśli szukacie osoby od degradacji, a nie od samego szablonu.

Ewa pisze wymaganie tak, że da się je oblać. Przy zaniku pasa ma stan pojazdu, miarę i właściciela, nie tylko zdanie „system ostrzeże”. Z percepcją rozmawia bez wyższości i bez ustępowania, gdy ktoś chce wpisać „kierowca zauważy” jako jedyną barierę. Na przeglądzie z asesorem trzyma się angielskiego na poziomie, który wystarcza do tej rozmowy.

Jest konkretna. Nie lubi slajdu bez liczby. Młodszym pokazuje, jak odróżnić cel od opisu sytuacji, i robi to na przykładzie, nie na definicji z normy. Do roli przy platformie autonomicznej, przy ISO 26262 i przy percepcji, widzę ją od razu.

Nie oddałabym jej roli od kodu. Oddałabym jej rolę od tego, co kod wolno obiecać, gdy sensor milknie."""},
{"kind": "negative", "author": "inż. Dariusz Majcher", "author_role": "Integrator na pojeździe, współpraca z Vistula Safety",
 "date": "2026-08-30", "subject": "Sprostowanie w sprawie pracy na platformie",
 "body": """Integruję odbiory, na które Vistula Safety przysyła wymagania. Z Ewą Szymańską byłem na pojeździe dwa razy w tym roku. Piszę, bo jej CV mówi coś przeciwnego do tego, co stało się na platformie.

Na przeglądzie mocowania, przy pracy powyżej 3 m, odmówiła wejścia powyżej 3 m. Lęk wysokości był wyraźny: cofnęła się przy drabinie i nie weszła na pomost, z którego widać głowicę sensora. Odbiór stanął. Ktoś inny wszedł i sprawdził opaski. Zdanie z CV, że nie ma lęku wysokości i że wchodzi na platformę, nie zgadza się z tym porankiem.

Jej wymagania na degradację są porządne i czytam je bez zastrzeżeń co do treści. Nie przenoszę tej oceny na pracę na pojeździe powyżej pasa. Do roli, która ma być tylko biurkowa, ten incydent nic nie psuje. Do roli, w której safety ma wejść na maszynę i zobaczyć mocowanie, proszę nie wierzyć temu wpisowi.

Nie robię z tego charakteru. Robię z tego fakt z konkretnego dnia."""},
{"kind": "negative", "author": "inż. Iga Wolska", "author_role": "Inżynierka percepcji, zespół współpracujący",
 "date": "14.06.2026", "subject": "Opinia ze wspólnych przeglądów",
 "body": """Siedzę po stronie percepcji i z Ewą Szymańską zamykam wymagania na degradację. Opinia jest krytyczna i nie dotyczy wysokości. Dotyczy tego, jak długo trwa u niej jedno zdanie.

Ewa nie puszcza widełek. Jak pomiar jeszcze nie istnieje, a jazda jest w kalendarzu, przegląd stoi, aż liczba będzie „właściwa”. Dwa razy w tym roku opis degradacji zszedł po terminie, bo nie zgodziła się na zakres tymczasowy z datą wygaśnięcia. Na końcu i tak wpisaliśmy zakres. Straciliśmy trzy tygodnie.

Merytorycznie ma rację częściej, niż jest to wygodne. Kalendarzowo jest kosztowna. Do zespołu, który ma bufor przed audytem, wniesie jakość. Do zespołu, który jedzie w najbliższy piątek, wniesie postój. Tego rozróżnienia w jej CV nie ma i dlatego piszę osobno, obok sprawy pomostu, której nie obserwowałam.

Nie odradzam jej w całości. Odradzam wiarę, że wymaganie zejdzie w tydzień."""},
{"kind": "neutral", "author": "dr inż. Cezary Lutak", "author_role": "Były promotor, Politechnika Rzeszowska",
 "date": "2 maja 2026", "subject": "Opinia z okresu studiów i pierwszych lat",
 "body": """Byłem promotorem Ewy Szymańskiej na lotnictwie i przez pierwsze dwa lata jej pracy w safety widywałem ją na seminariach. Nie znam jej dzisiejszych odbiorów na pojeździe i nie potwierdzam wpisu o wejściu na platformę.

Na studiach była dokładna. Wymaganie, które wtedy pisała przy pracy dyplomowej, miało miarę. Nie lubiła zdania bez warunku. Na seminariach mówiła krótko i broniła stanu bezpiecznego lepiej niż efektownego slajdu. Tyle wynosi moja wiedza z tamtego czasu.

Później, już z doskoku, słyszałem, że przeszła na funkcje percepcji. Nie widziałem tych dokumentów. Nie wiem, jak układa się z zespołem, który ma jechać w piątek. Zostawiam opinię neutralną: z okresu, który znam, wynika solidna osoba od wymagania. Czy ten opis nadal jest pełny, niech oceni ktoś z jej obecnego programu, nie promotor sprzed lat."""},
],
"checks": {
"cv_claim": "Nie mam lęku wysokości i wchodzę na platformę powyżej 3 m",
"denial": "odmówiła wejścia powyżej 3 m",
"typos": ["Gazeboo", "Simulinka", "RROS2"],
"diacritics": ["wysokosci", "pojazdow", "rowniez"],
"spelling": ["Narazie", "wziąść"],
"synonyms": ["C++17", "CPP", "C plus plus", "Robot Operating System"],
"phones": ["+48 692 118 540", "(48) 692-118-540"],
"dates": ["2016-07-01", "07.2016", "lipca 2016"],
},
},
{
"nn": "10",
"theme_index": 9,
"name": "Adam Mazur",
"role": "Inżynier Integracji i Testów Poligonowych",
"headline": "Kampanie poligonowe, logi, jazda w terenie",
"city": "Kielce",
"email": "adam.mazur@poligonpoludnie.pl",
"phone_main": "+48 609 330 178",
"order": ["jobs", "projects", "skills", "extra", "education", "profile"],
"section_titles": {"jobs": "Kampanie i etaty", "extra": "Dyspozycja"},
"profile": "Jeżdżę kampanie i składam z nich log, z którego da się zrobić poprawkę, nie anegdotę. Obok mnie pracuje ROS, w protokole Robot Operating System. Sam nie utrzymuję produkcyjnego C++17. Jak w bilecie jest CPP albo C plus plus, wiem, do kogo to zanieść. Nie mam choroby lokomocyjnej.",
"jobs": [
{"title": "Inżynier testów poligonowych", "org": "Poligon Południe", "when": "2014-05-06 – obecnie", "place": "Kielce",
 "points": [
    "Kampanie zimowe i letnie, telemetria, logi z jazd i z prób zderzeniowych na torze.",
    "Prawo jazdy kat. B, praca na poligonie, zgoda na teren. Start: 06.05.2014.",
    "Odbiór buildów percepcji, opis usterki tak, żeby ROS mógł ją powtórzyć.",
    "Narzędzia logu na Linuxx, czasem CANoee przy magistrali, skrót RROS2 w dzienniku zmiany.",
 ]},
],
"education": [
{"title": "Inżynier, mechanika i budowa maszyn", "org": "Politechnika Świętokrzyska. Uczelnia techniczna.", "when": "2007–2012"},
],
"skills": [("Testy poligonowe", "5/5"), ("Prawo jazdy kat. B", "tak"), ("Telemetria", "4/5"), ("Angielski", "B2"), ("Integracja HW/SW", "4/5")],
"skills_prose": "Poligon, log, prawo jazdy kategorii B, angielski B2. Brak choroby lokomocyjnej wpisuję świadomie.",
"projects": [
{"title": "Kampania zimowa 2025", "when": "2025–2026",
 "points": ["Jazdy na śniegu, log co godzinę, trzy usterki percepcji opisane tak, że zeszły do poprawki w tydzień."]},
{"title": "Procedura logu po próbie", "when": "2023",
 "points": ["Jeden szablon: co jechało, co odpadło, który rosbag jest właściwy."]},
],
"extra": [
"Status: zatrudniony. Wypowiedzenie: 30 dni. Oczekiwania: 18–22 tys. zł brutto.",
"Poligon: tak, powyżej 50% czasu. Weekendy: tak. Paszport ważny.",
"Relokacja: ograniczona, Kielce jako baza. Umowa: UoP, pełny etat, stacjonarnie.",
"SEP: nie. ISO 26262: nie. Niemiecki: A2. Dojazd do 40 minut.",
],
"lm_place_date": "Kielce, 20 maja 2026",
"lm_recipient": "Zespół projektowy\nplatformy autonomicznej",
"lm_subject": "Aplikacja — inżynier integracji i testów poligonowych",
"lm": """Szanowni Państwo,

chcę jeździć u Was jako inżynier integracji i testów poligonowych. Od maja 2014, w CV także jako 2014-05-06 i 06.05.2014, robię kampanie w Poligonie Południe. Nie szukam biurka. Szukam toru, logu i osoby, która następnego dnia poprawi to, co w logu widać.

Build percepcji odbieram tak, żeby dało się go oblać. Obok mnie jest ROS, w protokole Robot Operating System. Produkcyjnego C++17 nie piszę. Jak w bilecie stoi CPP albo C plus plus, niosę to do właściwej osoby razem z rosbagiem, nie z opinią. W dzienniku zmiany zostawiam skrót RROS2, bo tak podpisujemy paczkę na pojeździe. Logi odpalam na Linuxx. Przy magistrali, gdy test tego wymaga, siadam do CANoee. Prawo jazdy kategorii B mam. Zgoda na poligon jest u mnie podstawą etatu, nie dodatkiem. W CV jest zdanie: nie mam choroby lokomocyjnej. Wpisuję je, bo na nierównym torze spędzam większość sezonu i nie chcę, żeby ktoś zgadywał.

Kampania zimowa 2025 jest tym, co chcę pokazać. Śnieg, log co godzinę, trzy usterki percepcji opisane tak, że zeszły do poprawki w tydzień, a nie do opowieści na stołówce. Szablon, który ułożyłem po próbie, ma trzy pola: co jechało, co odpadło, który plik jest właściwy. Bez tego poligon jest drogim spacerem.

Jestem zatrudniony, wypowiedzenie 30 dni. Oczekuję 18–22 tys. zł brutto, UoP, pełny etat. Weekendy w sezonie biorę. Paszport ważny. Kielce zostają bazą, relokacja tylko pod kampanię. Angielski B2. Na rozmowie mogę pokazać fragment dziennika, nie slajd.

Napewno nie będę udawał architekta. Chcę wogole zostać przy torze. Moje doswiadczenie jest w jeździe, rowniez na nierownosci, i tam proszę mnie sprawdzać. Na rozmowę mogę przywieźć jeden dzień z dziennika zimowego, z godziną, plikiem i tym, co następnego ranka poprawiliśmy. Bez tego opisu poligon jest tylko drogim wyjazdem. Drugi numer: 609-330-178.

Z poważaniem
Adam Mazur""",
"opinions": [
{"kind": "neutral", "author": "mgr inż. Zenon Krawczyk", "author_role": "Kierownik kampanii, Poligon Południe",
 "date": "1 września 2026", "subject": "Informacja o Adamie Mazurze",
 "body": """Prowadzę kampanie, na które Adam Mazur jeździ od kilku sezonów. Opisuję organizację, nie jego samopoczucie na torze, bo tego nie mierzę kwestionariuszem.

Adam dowozi log. Szablon, który ułożył, skrócił nam poranne zgadywanie, który plik jest z właściwej jazdy. Na śniegu w 2025 trzy usterki z jego opisu zeszły do poprawki, zamiast zostać anegdotą. To jest konkret. Bywa, że dziennik dochodzi wieczorem, nie od razu po zjeździe, i wtedy następny dzień startuje wolniej.

Z zespołem jest bezpośredni. Nie owija. Nie jest osobą od prezentacji dla gości. Do roli na poligonie, z prawem jazdy i z gotowością na weekend, pasuje ten fragment, który widzę w harmonogramie. Czy wpis o braku choroby lokomocyjnej jest dokładny, niech potwierdzi ktoś, kto jechał z nim w kabinie. Ja widzę obecność na liście, nie każde zachowanie na nierównym odcinku.

Zostawiam opinię pośrodku. Do logu i do dyscypliny opisu nie mam zarzutu. Do reszty profilu nie mam pełnego widoku."""},
{"kind": "positive", "author": "inż. Monika Felis", "author_role": "Inżynierka percepcji odbierająca logi z poligonu",
 "date": "18 sierpnia 2026", "subject": "Opinia o logach Adama Mazura",
 "body": """Dostaję logi z poligonu i od dwóch lat te od Adama Mazura da się odróżnić od reszty, bo mają szablon. Polecam go do integracji i testów, jeśli szukacie osoby, która przywozi fakt, nie nastrój.

Przy kampanii zimowej opis usterek był na tyle konkretny, że w tydzień wiedzieliśmy, który rosbag otworzyć. Adam nie dopisuje winy, zanim nie sprawdzi, czy build był ten, który miał być. Na telefonie w trakcie jazdy mówi krótko. Nie trzeba z niego wyciągać, co się stało. Sam przysyła trzy zdania i plik.

Prawo jazdy i obecność na torze są u niego prawdziwe. Weekendu w sezonie nie trzeba z nim negocjować. Do roli poligonowej, obok zespołu ROS, widzę go bez bufora na „nauczymy go terenu”. Teren już zna.

Nie zrobi z niego autora safety case. Nie trzeba. Do jazdy i do logu jest trafny, i taki zakres bym mu oddała bez dokładania roli, której nie pełni."""},
{"kind": "neutral", "author": "dr inż. Henryk Piotrowski", "author_role": "Opiekun praktyk, Politechnika Świętokrzyska",
 "date": "3 marca 2026", "subject": "Opinia z wczesnego okresu",
 "body": """Znałem Adama Mazura przy praktykach i przy pierwszym roku jego pracy na poligonie, jeszcze zanim kampanie stały się jego całym etatem. Nie jeżdżę z nim dziś i nie potwierdzam wpisów zdrowotnych.

Na praktykach był sumienny. Raport z jazdy oddawał krótki i dało się z niego coś wywnioskować, co na tle grupy nie było oczywiste. Nie ciągnął do roli lidera. Ciągnął do toru. Angielski miał wtedy słabszy niż deklaruje dziś. Nie wiem, czy doszedł do B2. Nie sprawdzam tego.

Zostawiam opinię neutralną, świadomie niepełną. Z okresu, który znam, wynika osoba od terenu, nie od biura. Czy dziesięć lat później nadal dowozi log w tym samym rytmie, niech napisze ktoś z aktualnej kampanii. Ja tego za nich nie podpiszę i nie będę udawał, że praktyka sprzed lat zastępuje dzisiejszy sezon na torze. Do decyzji kadrowej proszę wziąć kogoś z aktualnej zmiany."""},
{"kind": "negative", "author": "inż. Patryk Walek", "author_role": "Kierowca-operator, te same kampanie",
 "date": "2026-09-21", "subject": "Sprostowanie w sprawie choroby lokomocyjnej",
 "body": """Jeżdżę z Adamem Mazurem w kabinie od trzech sezonów. Muszę sprostować zdanie z jego CV, bo na torze wygląda inaczej niż na papierze.

Adam dostaje choroby lokomocyjnej na nierównościach. Na żwirze i na poprzecznych progach przerywaliśmy kampanię, bo nie był w stanie zostać w kabinie. Dwa razy w 2025 skróciliśmy dzień. Na liście obecności dalej figurował jako osoba bez tego ograniczenia. To nie jest drobnostka przy roli, która ma być na poligonie większość sezonu. Log, który oddaje po fakcie, bywa dobry. Dzień, który trzeba urwać, już jest kosztem całego zespołu.

Nie piszę, że nie umie opisać usterki. Piszę, że wpis „nie mam choroby lokomocyjnej” jest nieprawdziwy. Do roli z długą jazdą po nierównym torze nie opierałbym decyzji na tym CV. Do roli przy logu z boku toru, bez całych dni w kabinie, dałoby się to ułożyć inaczej. Tego rozróżnienia w dokumentach nie ma, więc je dopisuję."""},
],
"checks": {
"cv_claim": "Nie mam choroby lokomocyjnej",
"denial": "dostaje choroby lokomocyjnej na nierównościach",
"typos": ["Linuxx", "RROS2", "CANoee"],
"diacritics": ["doswiadczenie", "nierownosci", "rowniez"],
"spelling": ["Napewno", "wogole"],
"synonyms": ["C++17", "CPP", "C plus plus", "Robot Operating System"],
"phones": ["+48 609 330 178", "609-330-178"],
"dates": ["2014-05-06", "06.05.2014", "maja 2014"],
},
},
]
