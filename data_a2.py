# -*- coding: utf-8 -*-
"""Kandydaci 02–06."""

PEOPLE = [
{
"nn": "02",
"theme_index": 1,
"name": "Marek Zieliński",
"role": "Inżynier ROS / Systemów Percepcji i Nawigacji",
"headline": "Nawigacja Nav2, kalibracja wielu LiDAR-ów, pojazdy placowe",
"city": "Kraków",
"email": "marek.zielinski@northline.pl",
"phone_main": "+48 602 118 903",
"order": ["skills", "profile", "jobs", "projects", "education", "extra"],
"section_titles": {"skills": "Warsztat", "jobs": "Zatrudnienie", "extra": "Logistyka"},
"profile": "Od kwietnia 2019 jestem przy nawigacji pojazdów, które wyjeżdżają z hali na plac. Kod krytyczny idzie w C++17. Na tablicy sprintu wpisuję CPP, a w mailu do dostawcy rozwijam to jako C plus plus, bo skrót bywa u nich mylony z zupełnie innym narzędziem. Integracja wisi na ROS, w umowie nazwanym Robot Operating System. Nie zmieniam miasta.",
"jobs": [
{"title": "Inżynier nawigacji", "org": "Northline Automotive", "when": "2019-04-01 – obecnie", "place": "Kraków",
 "points": [
    "Kierownik zespołu nawigacji, 6 osób, od startu pracy w Northline.",
    "Nav22 na przejeździe hala–plac, progi prędkości i omijanie wózków.",
    "Kalibracja trzech LiDAR-ów, Gazeboo do powtórki scen z placu, dystrybucja Humbel.",
    "Odbiory z dostawcą sensora po angielsku, poziom B2.",
 ]},
{"title": "Programista sterowania", "org": "Zakład Automatyki AGH", "when": "02/2014 – 03/2019", "place": "Kraków",
 "points": ["Regulatory i symulacja, zanim wszedłem w stos ROS na pojeździe."]},
],
"education": [
{"title": "Magister, automatyka i robotyka", "org": "AGH w Krakowie. Uczelnia techniczna.", "when": "2012–2014"},
{"title": "Inżynier, automatyka i robotyka", "org": "AGH w Krakowie", "when": "2008–2012"},
],
"skills": [("ROS 2 i DDS", "5/5"), ("C++17", "4/5"), ("SLAM i nawigacja", "5/5"), ("Python 3", "3/5"), ("Gazebo", "4/5"), ("Angielski", "B2"), ("Niemiecki", "B1"), ("Prawo jazdy kat. B", "tak")],
"skills_prose": "ROS 2, C++17, nawigacja, angielski B2, niemiecki B1, prawo jazdy kategorii B.",
"projects": [
{"title": "DepotNav, hala i plac", "when": "2021–2026",
 "points": ["Przejazd z magazynu na plac bez operatora w pętli, z ręcznym przejęciem przy bramie.", "Trzy LiDAR-y, wspólna ramka, test na mokrym betonie."]},
{"title": "Pakiet progów prędkości", "when": "2023",
 "points": ["Ograniczenia przy ludziach na placu, spięte z Nav2 i z przyciskiem bezpieczeństwa."]},
],
"extra": [
"Status: zatrudniony. Wypowiedzenie: 90 dni. Oczekiwania: 28–32 tys. zł brutto.",
"Relokacja: nie. Miasto bazowe: Kraków. Delegacje: do 20% czasu. Paszport ważny.",
"Umowa: UoP, pełny etat, model hybrydowy. Dojazd do 35 minut.",
"Poligon terenowy: ograniczony. ISO 26262: nie. SEP: nie. Scrum: tak.",
],
"lm_place_date": "Kraków, 2 października 2026",
"lm_recipient": "Zespół projektowy\nplatformy autonomicznej",
"lm_subject": "Aplikacja — inżynier ROS / percepcja i nawigacja",
"lm": """Szanowni Państwo,

chcę dołączyć do roli inżyniera ROS / systemów percepcji i nawigacji. W Northline Automotive od 2019-04-01 dowożę nawigację na pojazdach, które naprawdę opuszczają halę. Nie szukam kolejnego stanowiska „od slajdów o autonomii”. Szukam zespołu, w którym planer, lokalizacja i przycisk bezpieczeństwa spotykają się na jednej maszynie, zanim ktokolwiek nazwie to demo.

Mój stos to ROS, w dokumentacji odbioru zapisywany jako Robot Operating System. Kod ścieżki i ograniczeń piszę w C++17. W Jirze zostawiamy skrót CPP, a do dostawcy LiDAR-u idzie zdanie z rozwinięciem C plus plus, bo inaczej wraca pytanie, o który kompilator chodzi. W CV jest wpis, że jestem kierownikiem zespołu nawigacji, 6 osób. Tak organizuję pracę DepotNav: przeglądy, podział paczek i odbiór jazdy na placu. Obok tego sam utrzymuję Nav22, kalibrację trzech skanerów i sceny w Gazeboo. Ostatnią integrację robiliśmy na dystrybucji Humbel, zanim przeszliśmy na nowszy obraz.

Projekt, który chcę pokazać, to przejazd hala–plac. Pojazd wyjeżdża z magazynu, trzyma korytarz między wózkami i staje przed bramą tak, żeby operator mógł przejąć bez szarpnięcia. Najtrudniejsze nie było samo planowanie. Najtrudniejsze było to, że mokry beton zmieniał odbicia i ludzie wchodzili w korytarz bez kamizelki. Progów prędkości nie traktuję jako ozdoby. Jak człowiek jest w strefie, pojazd ma jechać wolniej, nawet jeśli planer „widzi” czystą ścieżkę.

Z zespołem mechaniki i od magistrali dogaduję się przez konkret: przesunięcie sensora, nowy takt, nowa ramka. Nie lubię wspolpraca zapisywanej tylko w slajdzie. Wolę, żeby zespol miał jeden log i jedną osobę, która mówi, czy jutro jedziemy. Jezyk angielski mam na B2 i na tym poziomie zamykam odbiór z dostawcą. Niemiecki B1 wystarcza do czytania ich notatek, nie do negocjacji.

Jestem zatrudniony, wypowiedzenie trwa 90 dni. Oczekuję 28–32 tys. zł brutto, UoP, pełny etat, hybryda. Krakowa nie zmieniam. Delegacje do 20% czasu są możliwe, paszport mam. Na poligon w błoto nie będę się zapisywał jako kierowca testowy. Napewno mogę wziąść na siebie nawigację i odbiór jazdy na placu podobnym do DepotNav. Drugi numer, gdyby służbowy nie działał: (48) 602 118 903.

Z poważaniem
Marek Zieliński""",
"opinions": [
{"kind": "neutral", "author": "Filip Edelman", "author_role": "Kierownik programu DepotNav, Northline Automotive",
 "date": "9 października 2026", "subject": "Notatka o współpracy z Markiem Zielińskim",
 "body": """Prowadzę program DepotNav od 2022 roku. Marek Zieliński jest w nim od strony nawigacji. Znam jego pracę z jazd, statusów i rozmów z dostawcą. Nie prowadzę mu review linia po linii, więc nie oceniam warsztatu CPP.

Na placu wynik jest prawdziwy: przejazd hala–plac da się powtórzyć, a progi przy ludziach działają. Marek dowozi kolejne wersje w rytmie, który da się wpisać w okno testu. Bywają tygodnie, w których poprawka kalibracji schodzi później, niż zapowiedział, zwykle po zmianie mocowania, nie po zniknięciu z projektu.

W rozmowie jest konkretny i dość szorstki. Z mechaniką nie ma otwartego konfliktu, ale nie jest też osobą, która pierwsza rozładowuje napięcie. Ludzie z jego otoczenia sami układają sobie kolejność zadań. Nie sprawdzam, jaki ma tytuł na slajdzie. Dla programu liczy się to, czy jazda w piątek wstaje.

Nie składam ani gorącej rekomendacji, ani sprzeciwu. Do roli przy nawigacji na pojeździe placowym ma fragment, który widziałem na własne oczy. Resztę, w tym kwestię tego, kto formalnie prowadzi zespół, zostawiam osobom, które siedzą z nim w repozytorium."""},
{"kind": "positive", "author": "mgr inż. Beata Krupa", "author_role": "Dyrektorka techniczna, Northline Automotive",
 "date": "14.09.2026", "subject": "Rekomendacja Marka Zielińskiego",
 "body": """Znam Marka Zielińskiego od 2019 roku, od momentu kiedy wszedł do Northline przy nawigacji. Rekomenduję go do pracy przy ROS i przy pojeździe, który ma wyjechać z hali, a nie zostać w prezentacji.

Marek jest osobą, której oddaję odbiór jazdy. Przy DepotNav to on domykał kryterium: pojazd wyjeżdża, trzyma korytarz i staje przed bramą tak, że operator nie musi łapać kierownicy w ostatniej sekundzie. Jak mokry beton psuł odbicia, nie tłumaczył się pogodą. Przywoził nową maskę i powtarzał przejazd. Z dostawcą sensora rozmawia po angielsku na tyle spokojnie, że nie muszę siedzieć na tym spotkaniu.

Jest wymagający wobec ludzi obok i nie owija ust. W zespole, który lubi miękkie statusy, bywa to męczące. W zespole, który ma w piątek jechać, jest to zaleta. Nie widziałam, żeby zostawiał pojazd w stanie „u mnie działa”.

Jeśli szukacie osoby do nawigacji na maszynie placowej, z prawem jazdy i z gotowością do krótkich wyjazdów, Marek jest wyborem, który bym powtórzyła. Nie obiecam, że będzie najłagodniejszym współpracownikiem na piętrze. Obiecuję, że jazda, którą podpisze, zwykle daje się powtórzyć."""},
{"kind": "neutral", "author": "dr inż. Alicja Habrajska", "author_role": "Była opiekunka, Zakład Automatyki AGH",
 "date": "wrzesień 2026", "subject": "Opinia z okresu przed Northline",
 "body": """Opiekowałam pracę Marka Zielińskiego na AGH i przez pierwszy rok jego etatu byłam w kontakcie z zespołem, zanim przeszłam na inny wydział. Ta opinia dotyczy okresu do 2019 roku i tylko tego, co widziałam później z doskoku. Nie znam bieżącego repozytorium Northline.

Na uczelni był rzetelny. Regulatory, które oddawał, miały opis założeń i dało się je uruchomić komuś innemu. Nie był liderem koła naukowego i nie ciągnął do siebie roli osoby, która mówi w imieniu grupy. Wolał jeden układ i jeden wykres.

Później, już z Northline, dwa razy opowiadał na seminarium o przejeździe hala–plac. Mówił o progach i o kalibracji, nie o zarządzaniu ludźmi. Angielski na tych seminariach był wystarczający, bez swady, za to zrozumiały.

Nie mam podstaw, żeby oceniać jego dzisiejszy zakres obowiązków ani tytuł, którego używa w CV. Z okresu, który znam, wynika solidny inżynier od sterowania i wczesnego ROS. Czy to dziś jest ten sam zakres, nie rozstrzygnę."""},
{"kind": "negative", "author": "inż. Wojciech Cygan", "author_role": "Programista w zespole nawigacji, Northline Automotive",
 "date": "2026-10-03", "subject": "Sprostowanie do CV Marka Zielińskiego",
 "body": """Pracuję z Markiem Zielińskim w nawigacji od 2021 roku. Przeczytałem fragment CV, który rozszedł się po zespole, i nie mogę go zostawić bez komentarza.

W CV jest zdanie: kierownik zespołu nawigacji, 6 osób. Marek nie kierował zespołem nawigacji. Przez cały czas, od kwietnia 2019, formalnym leadem był ktoś inny, a Marek był jednym z programistów, mocnym przy Nav2 i przy kalibracji. Podział pracy układaliśmy sami. Na spotkaniu z dyrekcją Marek często mówił pierwszy, i z tego pewnie wziął się ten tytuł. Tytuł i rola to nie jest to samo. Nie prowadził ocen, nie rozdzielał urlopów, nie zamykał sprintu.

Jego kod nawigacji jest używalny i tego nie zabieram. DepotNav jeździ. Zabieram tylko opis roli. Jak szukacie leadu sześcioosobowej grupy, to nie jest ten zapis, który bym podpisał. Jak szukacie osoby od przejazdu i od skanerów, to jest inna rozmowa, już bez tego zdania z CV.

Dodam jeszcze, że w 02/2024, przy odbiorze z dostawcą, Marek przedstawiał się jako lead i musieliśmy to później prostować w protokole. Takie prostowanie kosztuje zespół więcej niż sam przejazd."""},
],
"checks": {
"cv_claim": "Kierownik zespołu nawigacji, 6 osób",
"denial": "nie kierował zespołem nawigacji",
"typos": ["Nav22", "Gazeboo", "Humbel"],
"diacritics": ["wspolpraca", "zespol", "Jezyk"],
"spelling": ["Napewno", "wziąść"],
"synonyms": ["C++17", "CPP", "C plus plus", "Robot Operating System"],
"phones": ["+48 602 118 903", "(48) 602 118 903"],
"dates": ["2019-04-01", "kwietnia 2019", "02/2024"],
},
},
{
"nn": "03",
"theme_index": 2,
"name": "Oliwia Nowak",
"role": "Inżynier ROS / Systemów Percepcji i Nawigacji",
"headline": "Symulacja, dane syntetyczne, mostki ROS",
"city": "Gdańsk",
"email": "oliwia.nowak@morskitor.dev",
"phone_main": "+48 733 220 145",
"order": ["projects", "skills", "jobs", "education", "profile", "extra"],
"section_titles": {"projects": "Projekty, od których zaczynam", "jobs": "Gdzie pracowałam", "extra": "Czego szukam"},
"profile": "Jestem trzy lata po dyplomie i najwięcej umiem w symulacji oraz w klejeniu węzłów. Produkcyjnego C plus plus nie prowadzę sama. Poprawki, które oddaję, są w C++17 i w repozytorium podpisane jako CPP. Obok siedzi zespół ROS, w umowie: Robot Operating System. Python 3 na poziomie 5/5, tym zamykam narzędzia.",
"jobs": [
{"title": "Inżynierka symulacji", "org": "Morski Tor", "when": "2023-09-01 – obecnie", "place": "Gdańsk",
 "points": [
    "Sceny w IsaacSIm: kałuże, sól, częściowo zasłonięty LiDAR na nabrzeżu.",
    "Mostek RROS2 do uczelnianego łazika i do naszej łodzi testowej.",
    "Skrypty w Pytom do składania zbioru uczącego z rosbagów.",
 ]},
],
"education": [
{"title": "Inżynier, mechatronika", "org": "Politechnika Gdańska. Uczelnia techniczna.", "when": "2019–2023, obrona czerwiec 2023"},
],
"skills": [("Python 3", "5/5"), ("ROS 2", "4/5"), ("Gazebo / Isaac Sim", "4/5"), ("C++17", "3/5"), ("SLAM", "3/5"), ("Angielski", "B2"), ("Scrum", "tak"), ("Open Source", "tak")],
"skills_prose": "Python na pierwszym miejscu, potem ROS 2, Isaac i Gazebo, C++17 słabiej niż skrypty. Angielski B2.",
"projects": [
{"title": "Zbiór „Nabrzeże”", "when": "09.2023 – 2026",
 "points": ["Dane syntetyczne do detekcji krawędzi pomostu w deszczu.", "Opis zbioru na GitHubie, licencja otwarta, użyty przez dwie osoby spoza firmy."]},
{"title": "Łazik PG, mostek", "when": "2022–2023",
 "points": ["Praca inżynierska: mostek sterowania i prosty SLAM w korytarzu wydziału."]},
],
"extra": [
"Status: dostępna od zaraz. Wypowiedzenie: 0 dni. Oczekiwania: 12–14 tys. zł brutto.",
"Relokacja: tak. Paszport ważny. Poligon: tak, do 40% czasu.",
"Umowa: UoP albo UZ, pełny etat. Model: stacjonarnie albo hybryda.",
"Prawa jazdy kat. B jeszcze nie mam. ISO 26262: nie. SEP: nie. Niemiecki: A1.",
],
"lm_place_date": "Gdańsk, 3 listopada 2026",
"lm_recipient": "Zespół projektowy platformy autonomicznej",
"lm_subject": "List — inżynierka ROS, symulacja i percepcja",
"lm": """Dzień dobry,

chcę aplikować na inżyniera ROS / systemów percepcji i nawigacji. Wiem, że nie jestem osobą z dziesięcioletnim stażem. Mam trzy lata w Morskim Torze i dyplom z Politechniki Gdańskiej. Najmocniej stoję tam, gdzie symulacja ma oszczędzić ludziom pierwszego tygodnia na placu: kałuże, zasłonięty skaner, powtarzalny rosbag.

Na co dzień siedzę przy Robot Operating System. W tickecie piszę ROS, a przy integracji z łodzią zostawiam jeszcze skrót RROS2, którego używamy lokalnie i który łatwo pomylić z nazwą dystrybucji. Kod, który ruszam w C++17, jest krótki. W repozytorium commity tego typu podpisuję CPP, a w opisie dla stażysty rozwijam C plus plus, żeby nie musiał zgadywać. Dużo więcej robię w Pythonie. W CV mam Python 3 na poziomie 5/5, bo tym składam zbiór „Nabrzeże” i narzędzia do rosbagów, w Pytom, na własnym laptopie. Sceny trzymam w IsaacSIm. Chcę, żeby ten opis był czytany razem z tym, co naprawdę uruchamia się u drugiej osoby, nie tylko u mnie.

Zbiór „Nabrzeże” jest o krawędzi pomostu w deszczu. Zależało mi, żeby dało się go postawić z README, i część tego stoi na GitHubie. Nie jest to produkt komercyjny w sensie floty. Jest to rzecz, z której da się zacząć rozmowę o tym, jak symulacja kłamie i gdzie przestaje kłamać. Praca inżynierska była skromniejsza: mostek i krótki SLAM w korytarzu. Lubiłam ten korytarz, bo usterka była nudna i przez to uczciwa.

Do zespołu wejdę bez prawa jazdy. Na poligon mogę jechać jako osoba od logów, nie jako kierowca. Relokacja jest możliwa, paszport mam, jestem dostępna od zaraz. Szukam UoP albo UZ, pełny etat, 12–14 tys. zł brutto. Angielski B2. Narazie nie udaję, że poprowadzę architekturę całej platformy. Chcę zpośród rzeczy, które już robię, wziąć symulację i mostki, i douczyć się reszty przy pojeździe. Moje doswiadczenie jest krótkie, rowniez dlatego wolę rolę, w której ktoś starszy patrzy na CPP. Juz nie chcę być jedyną osobą od „jakoś wstanie”.

Roboczą wersję tego listu miałam już 3 listopada 2025 i dopisuję tylko telefon, bo reszta się nie zestarzała. Drugi zapis numeru, jakby ktoś przepisywał z notesu: 733-220-145.

Oliwia Nowak""",
"opinions": [
{"kind": "positive", "author": "dr inż. Dorota Fenik", "author_role": "Opiekunka pracy inżynierskiej, Politechnika Gdańska",
 "date": "18 sierpnia 2026", "subject": "Opinia o Oliwii Nowak",
 "body": """Byłam promotorką pracy inżynierskiej Oliwii Nowak i potem dwa razy widziałam, co robi w Morskim Torze, bo firma przychodzi do nas z danymi. Piszę pozytywnie, w zakresie, który znam: symulacja, porządek w opisie i uczciwość wobec własnych braków.

Praca o mostku i SLAM-ie w korytarzu była skromna i domknięta. Oliwia nie dopisywała cudzych wykresów. Jak filtr się sypał, pisała, że się sypie, i pokazywała rosbag. W firmie, z tego co widziałam przy zbiorze „Nabrzeże”, trzyma opis danych tak, żeby obca osoba wiedziała, co jest syntetyczne. To rzadsze, niż się wydaje.

Na seminarium mówi krótko i po polsku swobodnie, po angielsku poprawnie, bez ozdobników. Nie widziałam jej w roli osoby, która prowadzi starszych inżynierów, i nie tego bym od niej teraz chciała. Widziałam osobę, która dowozi małą, sprawdzalną rzecz.

Rekomenduję ją do zespołu, w którym symulacja i dane są częścią percepcji, a obok jest ktoś od produkcyjnego C++. W takiej układance będzie pożyteczna od pierwszego miesiąca. W roli samodzielnej architektki stosu byłaby za wcześnie i ona sama to mówi."""},
{"kind": "negative", "author": "inż. Cezary Bończyk", "author_role": "Starszy programista, Morski Tor",
 "date": "01.10.2026", "subject": "Uwagi do poziomu Pythona",
 "body": """Siedzę z Oliwią Nowak w jednym repozytorium od września 2023. Piszę, bo jej CV poszło do ludzi i jest w nim zdanie, którego nie podpiszę.

W CV jest Python 3 na poziomie 5/5. Poziom Pythona bliższy 2 niż 5. Skrypty w Pytom, którymi składa zbiór, uruchamiają się u niej i często nie uruchamiają się u mnie. Przy podstawowym imporcie prosi o pomoc, a ścieżki ma wpisane do własnego katalogu domowego. Dwa razy w tym roku zbiór „Nabrzeże” nie wstał na czystej maszynie, choć README mówiło, że wstanie. To nie jest poziom, na którym oddaje się narzędzie drugiej osobie.

Sceny w IsaacSIm wymyśla sensownie. Ma oko do tego, co w deszczu jest trudne. Tego nie odbieram. Odbieram ocenę języka. Jak ktoś czyta „5/5” i liczy, że narzędzia percepcji będą u niej utrzymywane bez opiekuna, to się przeliczy.

Nie jest osobą konfliktową i nie ukrywa, gdy coś nie działa, o ile zapytać. Problem w tym, że CV pytań nie zadaje. Proszę czytać ten poziom Pythona ostrożnie."""},
{"kind": "negative", "author": "Nina Walczak", "author_role": "Kierowniczka małego zespołu, Morski Tor",
 "date": "2026-09-12", "subject": "Opinia o rytmie pracy",
 "body": """Prowadzę zespół, w którym Oliwia Nowak jest od symulacji. Opinia jest krytyczna i dotyczy rytmu, nie sympatii.

Oliwia zaczyna szeroko i kończy wąsko. Zbiór „Nabrzeże” miał mieć powtarzalny opis, a przez dwa kwartały opis był w jej głowie. Na statusie mówi, że jest „prawie”, i to „prawie” trwa. Jak się jej przypilnuje, dowozi. Jak się nie przypilnuje, temat rozłazi się na kolejne warianty kałuży, z których żaden nie jest tym, którego używa percepcja.

Z ludźmi jest w porządku, nie przerzuca winy. Brakuje jej domknięcia. Do roli, w której symulacja ma zasilać pojazd w konkretnym tygodniu kampanii, weszłabym z buforem i z osobą, która sprawdzi, czy paczka naprawdę wstaje. Bez tego bufora nie oddałabym jej samego terminu jazdy.

To nie jest opinia „nie zatrudniać”. To jest opinia „nie wierzyć w samodzielny termin”."""},
{"kind": "neutral", "author": "Leon Hryn", "author_role": "Współautor zbioru otwartego, współpracownik zewnętrzny",
 "date": "5 maja 2026", "subject": "Krótka opinia z GitHuba i z dwóch calli",
 "body": """Z Oliwią Nowak nie siedzę w jednym biurze. Użyłem fragmentu zbioru „Nabrzeże” i dwa razy rozmawialiśmy na callu, raz w 2025, raz w 2026. Tyle widziałem. Nie znam jej kodu C++ i nie potwierdzam wpisu o poziomie Pythona.

Opis danych, który dostałem, pozwolił mi odróżnić scenę syntetyczną od nagrania. Na callu tłumaczyła ograniczenia zbioru bez obrony na siłę. Jak nie wiedziała, mówiła, że dopyta. To było porządne. Nie wiem, jak wygląda jej codzienność w firmie ani czy terminy, o których słyszałem z drugiej ręki, są jej winą.

Angielski na callu był wystarczający do tej rozmowy. Nie oceniam, czy uniesie odbiór z dostawcą sensora.

Nie rekomenduję i nie odradzam. Z mojego wąskiego kontaktu wynika osoba, która umie opisać, co jest w danych, i która nie udaje, że dane są czymś więcej. Do oceny reszty profilu potrzeba kogoś z jej zespołu."""},
],
"checks": {
"cv_claim": "Python 3 na poziomie 5/5",
"denial": "Poziom Pythona bliższy 2 niż 5",
"typos": ["IsaacSIm", "RROS2", "Pytom"],
"diacritics": ["doswiadczenie", "rowniez", "Juz"],
"spelling": ["Narazie", "zpośród"],
"synonyms": ["C++17", "CPP", "C plus plus", "Robot Operating System"],
"phones": ["+48 733 220 145", "733-220-145"],
"dates": ["09.2023", "2023-09-01", "listopada 2025"],
},
},
]
