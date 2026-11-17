# -*- coding: utf-8 -*-
"""Kandydaci 04–06, konstrukcja / CAD."""

PEOPLE = [
{
"nn": "04",
"theme_index": 3,
"name": "Piotr Wiśniewski",
"role": "Konstruktor Mechanik / CAD",
"headline": "Obudowy IP67, MES, pole widzenia sensorów",
"city": "Poznań",
"email": "piotr.wisniewski@aurea-obudowy.pl",
"phone_main": "+48 512 640 778",
"order": ["jobs", "education", "skills", "projects", "profile", "extra"],
"section_titles": {"jobs": "Praca", "skills": "Narzędzia", "extra": "Dane do umowy"},
"profile": "Jestem konstruktorem obudów i mocowań. Przy osadzaniu czujników pracuję obok zespołu ROS, w umowie zapisanego jako Robot Operating System. Drobnych poprawek w C++17 nie prowadzę. Oddaję je osobom od CPP. Sam nie piszę produkcyjnego C plus plus. Zostaję przy blasze, uszczelnieniu i przy tym, co widać w kadrze sensora.",
"jobs": [
{"title": "Starszy konstruktor", "org": "Aurea Obudowy", "when": "06.2011 – obecnie", "place": "Poznań",
 "points": [
    "Obudowy masztu LiDAR, IP67, odlew i frezowanie, seria po pięćdziesiąt sztuk.",
    "MES wspornika zderzaka. Raport w Matlaba, model w SolidWorkz.",
    "Rozmieszczenie kamer pod pole widzenia, nie pod estetykę maski.",
    "Certyfikat ISO 26262 uzyskany 2021-05-12.",
    "Drobne płytki interfejsu sprawdzam w Alitum, nie projektuję ich sam.",
 ]},
],
"education": [
{"title": "Magister, mechanika i budowa maszyn", "org": "Politechnika Poznańska. Uczelnia techniczna.", "when": "2006–2011"},
],
"skills": [("CAD SolidWorks", "5/5"), ("MES", "4/5"), ("IP67 i uszczelnienia", "5/5"), ("Angielski", "B1"), ("Niemiecki", "A2"), ("SEP do 1 kV", "tak"), ("Prawo jazdy kat. B", "tak")],
"skills_prose": "SolidWorks na co dzień, MES przy wspornikach, angielski B1, SEP do 1 kV, prawo jazdy kategorii B.",
"projects": [
{"title": "Maszt IP67", "when": "2022–2025",
 "points": ["Obudowa głowicy, wymiana szyby bez zdejmowania całego masztu.", "Próba szczelności i poprawka rowka pod uszczelkę."]},
{"title": "Studium pola widzenia", "when": "2024",
 "points": ["Ustawienie trzech czujników tak, żeby słupek maski nie wycinał pasa z przodu."]},
],
"extra": [
"Status: zatrudniony. Wypowiedzenie: 60 dni. Oczekiwania: 20–24 tys. zł brutto.",
"Relokacja: nie. Delegacje: do 25%. Paszport ważny. Poligon: tak, krócej niż tydzień.",
"Umowa: UoP, pełny etat, praca stacjonarna. Dojazd do 30 minut.",
"Uprawnienia SEP do 1 kV. Scrum: nie.",
],
"lm_place_date": "Poznań, 12 września 2026",
"lm_recipient": "Zespół projektowy\nplatformy autonomicznej",
"lm_subject": "Aplikacja na konstruktora mechanika / CAD",
"lm": """Szanowni Państwo,

ubiegam się o rolę konstruktora mechanika / CAD. Od czerwca 2011 robię obudowy i mocowania w Aurei. Nie jestem programistą. Jestem od tego, żeby sensor miał suche wnętrze, sztywną podstawę i kadru, który ktoś od percepcji da się obronić.

Przy czujnikach stykam się z zespołem ROS. W protokole piszą Robot Operating System. Ja zostawiam im miejsce na wiązkę i na wymianę szyby. Jak proszą o drobną poprawkę opisu geometrii pod C++17, oddaję model, a kod podpisują ludzie od CPP. Produkcyjnego C plus plus nie ruszam i nie będę tego udawał. Moje narzędzie to SolidWorkz. Raport z MES wspornika schodzi u nas jeszcze przez Matlaba. Płytki, które siedzą w obudowie, oglądam w Alitum tylko po to, żeby nie przykręcić śruby w kondensator.

Certyfikat ISO 26262 uzyskany 2021-05-12 mam wpisany w CV, bo przy obudowie funkcji związanej z hamowaniem kazali nam przejść to szkolenie. Samo spotkanie było z maja 2021 i taką datę chcę zostawić przy tym wpisie, obok zapisu liczbowego. Chcę, żeby obudowa nie była dokładana po fakcie, kiedy elektronika już nie mieści się w przekroju. W Aurei kilka razy wygraliśmy z terminem właśnie dlatego, że rowek pod uszczelkę był w pierwszym modelu, nie w trzeciej poprawce. Maszt IP67, który chcę pokazać, pozwala zdjąć szybę bez zdejmowania głowicy. To nudne i to jest zaleta.

Na poligon jadę, gdy trzeba zobaczyć, jak mocowanie pracuje na wyboju. Nie jestem kierowcą testowym. SEP do 1 kV mam. Angielski B1, niemiecki A2. Czytam rysunek opisany po angielsku, na negocjacji umowy proszę o wsparcie. Relokacji nie biorę. Poznań zostaje miastem bazowym. Wypowiedzenie 60 dni, oczekiwania 20–24 tys. zł brutto, UoP, pełny etat, stacjonarnie.

Napewno nie szukam roli, w której CAD jest dodatkiem do slajdu. Chcę wogole zostać przy wytrzymalosc czesci i przy osłonie pojazdow. Drugi zapis numeru, bez prefiksu: 512 640 778.

Z poważaniem
Piotr Wiśniewski""",
"opinions": [
{"kind": "neutral", "author": "Irena Sobala", "author_role": "Kierowniczka projektu masztu, Aurea Obudowy",
 "date": "3 sierpnia 2026", "subject": "Informacja o pracy Piotra Wiśniewskiego",
 "body": """Prowadzę projekt masztu, przy którym Piotr Wiśniewski jest konstruktorem od 2022 roku. Opinia jest rzeczowa. Nie oceniam jego szkoleń spoza mechaniki, bo nie siedzę na tych listach obecności.

Maszt, który wyszedł z jego modelu, dało się złożyć i dało się na nim wymienić szybę bez rozbierania głowicy. To był warunek z percepcji i został spełniony. Przy MES wspornika raport przyszedł po terminie o tydzień, z uzasadnieniem, że zmieniło się obciążenie od nowego sensora. Uzasadnienie było prawdziwe. Tydzień i tak kosztował harmonogram.

W kontakcie jest oszczędny. Nie obiecuje terminu, którego nie trzyma, ale też nie uprzedza wcześniej, niż musi. Z programistami rozmawia przez geometrię, nie przez kod, i tak jest lepiej. Nie widziałam konfliktu, widziałam szorstkość.

Nie rekomenduję awansu na osobę od normy bezpieczeństwa. Rekomendować samą konstrukcję mogę w zakresie masztu, który znam. Reszty jego CV nie potwierdzam i nie obalam."""},
{"kind": "positive", "author": "mgr inż. Stefan Kula", "author_role": "Główny mechanik, Aurea Obudowy",
 "date": "19 czerwca 2026", "subject": "Opinia o Piotrze Wiśniewskim",
 "body": """Pracuję z Piotrem Wiśniewskim od wielu lat. Mogę go polecić jako konstruktora obudów i mocowań sensorów.

Piotr rysuje tak, że na hali da się to złożyć. Rowek pod uszczelkę, dostęp do śruby, promień, którego nie ma na obrazku z katalogu, tylko na części. Przy maszcie IP67 to on uparł się, żeby szybę zdejmować osobno. Serwis nam później za to dziękował, nie na slajdzie, tylko krótszym postojem. MES traktuje jako narzędzie do decyzji, nie jako obrazek do oferty. Jak wspornik nie wyszedł, zmieniał przekrój, a nie kolor wykresu.

Jest konkretny i czasem suchy. Młodszych poprawia krótko. Nie prowadzi prezentacji dla zarządu i nie trzeba go do tego zmuszać, jeśli w zespole jest ktoś inny od slajdów. Angielski ma roboczy. Na przeglądzie rysunku z dostawcą wolę, żeby obok był ktoś płynniejszy, a Piotr trzymał model.

Do roli konstruktora przy pojeździe z sensorami oddałbym go bez wahania. Do roli, w której trzeba bronić safety case przed asesorem, już nie. To nie jest jego półka i on tego nie ukrywa w codziennej pracy."""},
{"kind": "neutral", "author": "Monika Drabik", "author_role": "Technolożka, Aurea Obudowy",
 "date": "07.07.2026", "subject": "Opinia z technologii",
 "body": """Sprawdzam u nas modele pod obróbkę. Z Piotrem Wiśniewskim mam kontakt przy każdej większej obudowie od około 2018 roku. Nie znam jego certyfikatów i nie wypowiadam się o nich.

Jego modele zwykle da się ustawić na maszynie bez przerysowywania połowy operacji. Bywają miejsca, gdzie tolerancja jest ciaśniejsza, niż potrzeba, i wtedy wracam do niego z pytaniem. Poprawia. Nie dyskutuje dla samej dyskusji. Rysunek złożeniowy bywa ubogi w opis, za to geometria jest kompletna. Na hali wolę taką kolejność.

Nie widzę go jako osoby od kontaktu z klientem końcowym. Widzę go jako osobę od części. Jeśli rola, o którą pyta, jest od części i od pola widzenia sensora, ten fragment się zgadza z tym, co dostaję na produkcję. Jeśli rola jest od czegoś innego, nie mam tu wiedzy.

Zostawiam opinię bez stopnia „zatrudnić albo nie”. Do samej technologii jest przewidywalny."""},
{"kind": "negative", "author": "mgr inż. Celina Warda", "author_role": "Inżynierka bezpieczeństwa funkcjonalnego, współpracująca z Aureą",
 "date": "2026-08-21", "subject": "Sprostowanie w sprawie certyfikatu",
 "body": """Wspieram Aureę przy analizach, gdy obudowa wchodzi w funkcję związaną z hamowaniem. Z Piotrem Wiśniewskim pracowałam przy wsporniku i przy masztu. Piszę, bo w jego CV jest zdanie nieprawdziwe.

Piotr nie posiada certyfikatu ISO 26262. W maju 2021 był na szkoleniu z ISO 9001, które firma kupiła dla konstruktorów. W tytule prezentacji padła też norma bezpieczeństwa funkcjonalnego i Piotr wpisał ją do CV z datą 2021-05-12. Sprawdziłam listę uczestników i zakres. Nie było egzaminu z ISO 26262 i nie było certyfikatu. Na przeglądzie sam mylił ASIL z klasą szczelności, dopóki nie rozpisałam tego na tablicy.

Jego mechanika jest w porządku. Obudowy trzymają wymiar, a dostęp serwisowy przy maszcie jest przemyślany. Nie przenoszę tej oceny na bezpieczeństwo funkcjonalne. Proszę nie traktować tego wpisu jako spełnienia wymogu „certyfikat: tak”.

Jeśli rola jest czysto konstrukcyjna, ta pomyłka nie przekreśla człowieka, ale powinna być wykreślona z CV zanim ktokolwiek na niej oprze shortlistę."""},
],
"checks": {
"cv_claim": "Certyfikat ISO 26262 uzyskany 2021-05-12",
"denial": "nie posiada certyfikatu ISO 26262",
"typos": ["SolidWorkz", "Alitum", "Matlaba"],
"diacritics": ["wytrzymalosc", "czesci", "pojazdow"],
"spelling": ["Napewno", "wogole"],
"synonyms": ["C++17", "CPP", "C plus plus", "Robot Operating System"],
"phones": ["+48 512 640 778", "512 640 778"],
"dates": ["06.2011", "2021-05-12", "maja 2021"],
},
},
{
"nn": "05",
"theme_index": 4,
"name": "Katarzyna Lewandowska",
"role": "Konstruktor Mechanik / CAD",
"headline": "MES podwozia, punkty twarde, osłona podłogi",
"city": "Łódź",
"email": "k.lewandowska@liniapodwozi.pl",
"phone_main": "+48 695 441 220",
"order": ["profile", "projects", "jobs", "education", "skills", "extra"],
"section_titles": {"projects": "Realizacje", "jobs": "Doświadczenie", "skills": "Kompetencje"},
"profile": "Liczę podwozia i rysuję je tak, żeby spaw i punkt twardy dały się obronić liczbą, nie opinią. Z zespołem ROS, formalnie Robot Operating System, ustalam tylko masę sensora i ślad mocowania. Kodu w C++17 nie piszę. Jak w protokole pada CPP albo C plus plus, przekładam to na siłę i na otwór, nie na funkcję. Paszport ważny do 11.2028.",
"jobs": [
{"title": "Konstruktorka obliczeniowa", "org": "Linia Podwozi", "when": "2018-10-15 – obecnie", "place": "Łódź",
 "points": [
    "MES ramy i punktów twardych zawieszenia, modele w SolidWorkz i w Catiaa V5.",
    "Osłona podłogi z aluminium, masa przeciwko przebiciu na poligonie.",
    "Gotowość do delegacji: 80% czasu. Wyjazdy do spawalni i na pomiary.",
 ]},
{"title": "Konstruktorka", "org": "Biuro konstrukcyjne przy Politechnice Łódzkiej", "when": "15.10.2018 – etat od października 2018", "place": "Łódź",
 "points": ["Pierwsze modele ramy, zanim przeszłam na pełny etat w Linii Podwozi. Daty etatu i biura stykają się w październiku 2018."]},
],
"education": [
{"title": "Magister, mechanika i budowa maszyn", "org": "Politechnika Łódzka. Uczelnia techniczna.", "when": "2013–2018"},
],
"skills": [("CAD SolidWorks", "4/5"), ("CATIA", "4/5"), ("MES", "5/5"), ("Angielski", "B2"), ("Niemiecki", "A2"), ("Prawo jazdy kat. B", "tak")],
"skills_prose": "MES przede wszystkim, SolidWorks i CATIA obok, angielski B2, prawo jazdy kategorii B.",
"projects": [
{"title": "Rama mule, sezon 2024", "when": "2024–2025",
 "points": ["Przeliczenie punktów twardych po zmianie masy baterii.", "Spaw, który na pierwszym prototypie pękał przy progach, po zmianie przekroju przestał."]},
{"title": "Osłona podłogi", "when": "2023",
 "points": ["Płyta aluminiowa, kompromis masy i przebicia. Raport z próby na torze żwirowym."]},
],
"extra": [
"Status: zatrudniona. Wypowiedzenie: 30 dni. Oczekiwania: 16–19 tys. zł brutto.",
"Relokacja: ograniczona. Model: hybryda. Umowa: UoP, pełny etat.",
"Poligon: tak, przy pomiarze, nie jako kierowca. SEP: nie. ISO 26262: nie. Scrum: nie.",
"Dojazd do 45 minut. Weekendowe dyżury: nie.",
],
"lm_place_date": "Łódź, 20 października 2026",
"lm_recipient": "Zespół projektowy\nplatformy autonomicznej",
"lm_subject": "Aplikacja — konstruktorka mechanik / CAD, MES podwozia",
"lm": """Szanowni Państwo,

ubiegam się o rolę konstruktora mechanika / CAD, konkretnie od strony podwozia i liczenia, nie od strony obudowy elektroniki. W Linii Podwozi od 2018-10-15 robię MES ramy, punktów twardych i osłon. Chcę przejść tam, gdzie rama jest częścią pojazdu autonomicznego, a nie osobnym rysunkiem dokładanym do gotowej elektroniki.

Z ludźmi od ROS rozmawiam o masie i o śladzie mocowania. W ich umowie stos nazywa się Robot Operating System. Ja nie piszę w C++17. Jak w mailu pojawi się CPP albo C plus plus, oddaję im geometrię i zostawiam kod. Mój model idzie w SolidWorkz, a starsze złożenia ramy trzymam jeszcze w Catiaa V5, bo tak dostałam archiwum od poprzedniego biura. Nie mieszam tych dwóch światów w jednym pliku bez zapisu, co jest źródłem.

Projekt, który chcę pokazać, to rama mule z sezonu 2024. Po zmianie masy baterii punkty twarde przestały się zgadzać z tym, co było w pierwszym raporcie. Przeliczyłam je jeszcze raz, zmieniłam przekrój w miejscu, w którym spaw pękał na progach, i drugi prototyp tego pęknięcia już nie powtórzył. Osłona podłogi z aluminium była osobną decyzją: masa przeciwko przebiciu na żwirze. Nie lubię, gdy taki wynik jest zastępowany zdaniem „wygląda sztywno”.

W CV mam gotowość do delegacji na 80% czasu i paszport ważny do 11.2028. Wyjazd do spawalni albo na pomiar jest u mnie normalną częścią liczenia, bo liczba bez pomiaru jest tylko liczbą. Angielski B2, niemiecki A2, prawo jazdy kategorii B. Nie mam SEP ani certyfikatu ISO 26262. Szukam UoP, pełny etat, hybryda, 16–19 tys. zł brutto, wypowiedzenie miesiąc. Łódź może zostać bazą, relokacja tylko jeśli pomiar naprawdę tego wymaga.

Narazie nie chcę roli handlowej. To było wyjontkowo jasne już przy osłonie: albo jest raport, albo nie ma decyzji. Chcę, żeby moja analiza wytrzymalosciowa i obciazenia były czytane razem z modelem, a rozwiazanie dało się powtórzyć na drugim egzemplarzu. Numer bez spacji, gdyby ktoś wpisywał do centrali: 48695441220.

Z poważaniem
Katarzyna Lewandowska""",
"opinions": [
{"kind": "positive", "author": "mgr inż. Henryk Olczyk", "author_role": "Główny konstruktor, Linia Podwozi",
 "date": "11 maja 2026", "subject": "Rekomendacja Katarzyny Lewandowskiej",
 "body": """Prowadzę biuro, w którym Katarzyna Lewandowska liczy ramy od 2018 roku. Polecam ją do pracy przy podwoziu i przy MES.

Kasia nie oddaje wykresu bez założeń. Przy ramie mule, po zmianie masy baterii, sama wróciła do punktów twardych, zamiast bronić starego raportu. Spaw, który pękał na progach, przestał pękać po jej zmianie przekroju. To widziałem na drugim prototypie, nie w prezentacji. Osłonę podłogi potrafiła opisać jako kompromis masy i przebicia, bez dorabiania historii.

W zespole jest dokładna i dość cicha. Na przeglądzie mówi, gdy założenie jest złe, i milczy, gdy nie ma danych. Młodszych uczy opisu siatki, nie slajdu. Angielski wystarcza do czytania normy i do krótkiego calla z spawalnią.

Do roli konstruktorki obliczeniowej przy pojeździe oddałbym ją z przekonaniem. Nie oddałbym jej negocjacji z klientem ani prowadzenia safety case. Tego nie robi i nie powinna tego dopisywać."""},
{"kind": "negative", "author": "Kalina Bór", "author_role": "Koordynatorka wyjazdów pomiarowych, Linia Podwozi",
 "date": "2 marca 2026", "subject": "Sprostowanie w sprawie delegacji i paszportu",
 "body": """Układam wyjazdy pomiarowe naszego biura. Przy CV Katarzyny Lewandowskiej muszę sprostować dwie rzeczy, które rozjeżdżają się z kalendarzem.

W CV jest gotowość do delegacji na 80% czasu. W 2024 i w 2025 odmówiła wszystkich wyjazdów, które jej proponowałam: spawalnia, tor żwirowy, pomiar ramy u kooperanta. Za każdym razem powód był inny, skutek ten sam. Liczyła zdalnie z modelu. Model bez pomiaru, o którym sama lubi mówić, zostawał wtedy tylko modelem. To nie jest 80%. To jest odmowa wyjazdu.

Druga sprawa: paszport stracił ważność w marcu 2024. Widziałam skan, kiedy składałam wniosek na wyjazd zagraniczny do kooperanta. Wpis „ważny do 11.2028” nie zgadza się z tym skanem. Wyjazd wtedy odwołałam.

Jej liczenie w biurze bywa bardzo dobre i tego nie kasuję. Kasuję opis mobilności. Do roli, w której konstruktor ma jeździć na pomiar i za granicę, nie opierałabym decyzji na tym CV."""},
{"kind": "negative", "author": "inż. Fabian Róg", "author_role": "Konstruktor w tym samym biurze, Linia Podwozi",
 "date": "16 kwietnia 2026", "subject": "Opinia współpracownika",
 "body": """Siedzę z Katarzyną Lewandowską w jednym biurze od trzech lat. Opinia jest krytyczna i dotyczy współpracy, nie samej siatki MES.

Kasia liczy dokładnie i długo trzyma model u siebie. Pytanie o założenie potrafi wisieć dwa dni, bo „jeszcze sprawdza”. Na przeglądzie, gdy ktoś proponuje inne podparcie, broni swojego wariantu do momentu, aż liczba nie padnie. Jak liczba padnie przeciwko niej, zmienia model. Problem w tym, że zespół przez te dwa dni stoi. Przy osłonie podłogi technologia dwa razy prosiła o wczesny przekrój i dostała go w dniu, w którym już cięli blachę.

Nie podważam wyniku ramy mule. Podważam koszt dojścia do niego. Do zespołu, który ma szybkie iteracje z elektroniką i z percepcją, weszłaby z tarciem. Do zespołu, który daje jej tydzień spokoju na raport, weszłaby lepiej. Tego rozróżnienia w CV nie ma.

Nie piszę tego z niechęci. Piszę, bo sam czekałem na jej przekroje."""},
{"kind": "neutral", "author": "dr inż. Greta Majewska", "author_role": "Konsultantka MES, współpraca z Linią Podwozi",
 "date": "2026-06-08", "subject": "Opinia z przeglądów obliczeń",
 "body": """Recenzuję u Linii Podwozi wybrane raporty MES, średnio raz na kwartał. Katarzynę Lewandowską znam z tych przeglądów, nie z codzienności biura. Nie wiem, jak wyglądają jej delegacje, i nie potwierdzam wpisu o paszporcie.

Raporty, które dostałam, miały założenia, siatkę i wniosek. Przy ramie mule wniosek dało się obronić. Zadałam dwa pytania o spaw i dostałam odpowiedź z modelem, nie z ogólnikiem. To jest poziom, z którym da się pracować.

Nie widzę jej na przeglądzie jako osoby, która sprzedaje wynik. Widzę osobę, która wynik liczy. Czy w nowym zespole będzie na czas dla technologii, nie rozstrzygnę, bo nie widzę jej kalendarza.

Zostawiam opinię neutralną. Do samej jakości liczenia, w próbkach które czytałam, nie mam zastrzeżenia. Do reszty profilu nie mam podstaw. Gdyby ktoś chciał dopytać o sam raport, da się to zrobić na przeglądzie modelu, bez mojej obecności przy decyzji kadrowej."""},
],
"checks": {
"cv_claim": "Paszport ważny do 11.2028",
"denial": "paszport stracił ważność w marcu 2024",
"typos": ["SolidWorkz", "Catiaa"],
"diacritics": ["wytrzymalosciowa", "obciazenia", "rozwiazanie"],
"spelling": ["Narazie", "wyjontkowo"],
"synonyms": ["C++17", "CPP", "C plus plus", "Robot Operating System"],
"phones": ["+48 695 441 220", "48695441220"],
"dates": ["2018-10-15", "15.10.2018", "października 2018"],
},
},
{
"nn": "06",
"theme_index": 5,
"name": "Tomasz Wójcik",
"role": "Konstruktor Mechanik / CAD",
"headline": "Uchwyty sensorów, maszt kamery, dokumentacja warsztatowa",
"city": "Lublin",
"email": "tomasz.wojcik@lekton.pl",
"phone_main": "+48 781 305 662",
"order": ["skills", "jobs", "projects", "education", "extra", "profile"],
"section_titles": {"skills": "Co umiem", "jobs": "Gdzie robiłem", "projects": "Co zjechało z modelu"},
"profile": "Rysuję uchwyty i maszty. Przy pojeździe stoję obok ludzi od ROS, czyli Robot Operating System. Geometrię pod ich C++17 poprawiam w modelu, a kod w CPP i w C plus plus zostawiam im. Nie będę udawał programisty. 7 wdrożonych systemów komercyjnych mam wpisane, bo tyle tematów przeszło przez moje rysunki.",
"jobs": [
{"title": "Konstruktor", "org": "LEKTON", "when": "2022-03-01 – obecnie", "place": "Lublin",
 "points": [
    "Uchwyty LiDAR i kamer, dokumentacja do spawu i do frezowania.",
    "Modele w SolidWorkz. Notatki z pomiaru drgań masztu odpalam w Pytom na Linuxx.",
    "Złożenia wysyłam na warsztat bez pośrednika, 03/2022 był pierwszy temat seryjny.",
 ]},
],
"education": [
{"title": "Inżynier, mechanika i budowa maszyn", "org": "Politechnika Lubelska. Uczelnia techniczna.", "when": "2016–2021, obrona luty 2021"},
],
"skills": [("CAD SolidWorks", "5/5"), ("Dokumentacja wykonawcza", "4/5"), ("Pomiary drgań", "3/5"), ("Angielski", "B1"), ("Prawo jazdy kat. B", "tak")],
"skills_prose": "SolidWorks, rysunek wykonawczy, trochę pomiaru. Angielski B1. Prawo jazdy kategorii B.",
"projects": [
{"title": "Rodzina uchwytów sensora", "when": "2023–2026",
 "points": ["Jeden rząd otworów, trzy wysokości masztu, żeby nie rysować całości od zera przy każdej kamerze."]},
{"title": "Maszt kamery, drgania", "when": "2025",
 "points": ["Skrócenie wysięgu po pomiarze. Obraz przestał rozmazywać się na żwirze przy 20 km/h."]},
],
"extra": [
"Status: dostępny. Wypowiedzenie: 0. Oczekiwania: 14–17 tys. zł brutto.",
"Relokacja: tak. Poligon: tak. Paszport ważny. Umowa: B2B, pełny wymiar.",
"Model: stacjonarnie. SEP: nie. ISO 26262: nie. Niemiecki: brak. Scrum: nie.",
"Dojazd: do 50 minut albo relokacja.",
],
"lm_place_date": "Lublin, 1 marca 2026",
"lm_recipient": "Zespół projektowy platformy autonomicznej",
"lm_subject": "Aplikacja na konstruktora CAD",
"lm": """Dzień dobry,

chcę robić u Was konstruktora mechanika / CAD. W LEKTONIE od 2022-03-01 rysuję uchwyty sensorów i maszty kamer. Nie jestem od algorytmu. Jestem od tego, żeby uchwyt dało się pospawać, przykręcić i zdjąć bez demolkowania półki obok.

Ludzie od ROS, u nich w papierze Robot Operating System, przychodzą do mnie z nową wysokością kamery. Poprawiam model. Ich kod w C++17, w tickecie zapisany jako CPP albo rozwlekle jako C plus plus, nie jest moim commitem. Mój commit to złożenie. Robię je w SolidWorkz. Pomiar drgań masztu wrzucam do wykresu w Pytom, na Linuxx, bo tak stał komputer na warsztacie i nikt go nie wymienił. Wygląda to gorzej niż narzędzie z katalogu. Wykres da się odczytać.

W CV wpisałem 7 wdrożonych systemów komercyjnych. Tyle tematów dostało numery i zeszło na warsztat: uchwyty, maszt, osłona wiązki, drobne wsporniki. Pierwszy seryjny temat z marca 2022 pamiętam, bo wtedy pierwszy raz warsztat odesłał mi złożenie z uwagą o śrubie. Nie każdy z nich jest „systemem” w sensie, w jakim mówi o tym architekt. Dla mnie systemem jest rzecz, która jest na pojeździe i ma rysunek, z którego da się zrobić drugą sztukę. Rodzina uchwytów jest z tego powodu ważniejsza niż jeden ładny render. Jeden rząd otworów, trzy wysokości, bez rysowania całości od nowa.

Na poligon mogę jechać. Prawo jazdy kategorii B mam. Paszport ważny. Jestem dostępny od zaraz, szukam B2B, pełny wymiar, 14–17 tys. zł. Relokacja wchodzi w grę. Angielski B1, na callu z dostawcą wolę mieć obok kogoś pewniejszego, a sam pokażę model. SEP i ISO 26262 nie mam.

Napewno wole warsztat od prezentacji. Chcę wziąść rodzinę uchwytów i maszt, który przestał rozmazywać obraz, i zrobić z tego codzienną robotę, nie portfolio. Moje umiejetnosci są w polaczeniach i w sruby, nie w slajdzie. Drugi numer: 781-305-662.

Tomasz Wójcik""",
"opinions": [
{"kind": "neutral", "author": "Seweryn Duda", "author_role": "Brygadzista warsztatu, LEKTON",
 "date": "4 czerwca 2026", "subject": "Opinia z warsztatu",
 "body": """Składam u nas to, co konstruktory przysyłają. Tomasza Wójcika znam z rysunków i z tego, że schodzi na halę, kiedy coś nie pasuje. Nie liczę, ile „systemów” ma w CV. Liczę, czy otwór jest tam, gdzie ma być.

Część jego uchwytów dało się złożyć bez telefonu do biura. Część wymagała poprawki, zwykle promień albo śruba, która nie mieściła się w palec. Jak schodził na dół, poprawiał model tego samego dnia. Nie zawsze model wracał do nas z opisem, co się zmieniło. Wtedy składaliśmy drugi raz i zgadywaliśmy.

Na hali jest w porządku, nie udaje, że brudna część sama się poprawi. Nie oceniam jego angielskiego ani tego, czy ma być na B2B. Do samej współpracy warsztat–biuro jest używalny, z zapasem na poprawki. Ani nie chwalę go jako najlepszego rysunku w firmie, ani nie wyrzucam. Tyle widzę i tyle jestem gotów powtórzyć, gdyby ktoś dzwonił na halę zamiast czytać samo CV."""},
{"kind": "positive", "author": "mgr inż. Eliza Kmita", "author_role": "Kierowniczka biura, LEKTON",
 "date": "28 maja 2026", "subject": "Opinia o Tomaszu Wójciku",
 "body": """Prowadzę biuro, w którym Tomasz Wójcik rysuje od marca 2022. Polecam go do pracy przy uchwytach, masztach i dokumentacji, która ma zejść na warsztat, a nie zostać w renderze.

Tomek nie boi się hali. Jak maszt rozmazywał obraz na żwirze, skrócił wysięg po pomiarze, a nie po dyskusji o estetyce. Rodzina uchwytów z jednym rzędem otworów oszczędziła nam trzech zbędnych rysunków. Na przeglądzie mówi krótko i czasem za krótko, ale da się z tego zrobić zadanie.

Angielski ma słaby i nie wysyłam go samego do dostawcy. Na poligon jeździ bez marudzenia. Rysunek bywa brudny w opisie warstw i czysty w geometrii, która nas obchodzi. Do roli konstruktora przy sensorach na pojeździe widzę go od razu, z kimś obok do kontaktu z zagranicą.

Nie zrobi z niego safety managera i nie trzeba. Do blachy i do mocowania jest trafny."""},
{"kind": "neutral", "author": "Patryk Sól", "author_role": "Operator pomiaru drgań, współpraca z LEKTON",
 "date": "2026-04-19", "subject": "Opinia z pomiarów masztu",
 "body": """Mierzyłem drgania masztu kamery, przy którym Tomasz Wójcik przynosił kolejne długości wysięgu. Widziałem go trzy dni na placu i potem w mailach. Nie znam całego jego dorobku i nie potwierdzam liczby wdrożeń z CV.

Na placu słuchał wyniku. Jak obraz się rozmazywał, nie tłumaczył, że czujnik jest zły. Przynosił krótszy maszt. Wykres, który sam później narysował, zgadzał się co do kierunku z naszym pomiarem, choć narzędzie miał proste. Tyle potrafię powiedzieć uczciwie.

Nie wiem, jak wygląda jego dokumentacja na co dzień ani czy modele, o których mówili mi ludzie z hali, zawsze się składają. Z pomiaru wyszedł jako osoba, która nie ucieka od liczby. Czy to wystarcza do pełnej roli konstruktora na pojeździe autonomicznym, niech oceni ktoś, kto widzi też rysunki, nie tylko maszt.

Zostawiam opinię bez rekomendacji i bez sprzeciwu."""},
{"kind": "negative", "author": "inż. Norbert Fajkis", "author_role": "Konstruktor prowadzący, LEKTON",
 "date": "11 lipca 2026", "subject": "Sprostowanie liczby wdrożeń",
 "body": """Sprawdzam modele Tomasza Wójcika, zanim pójdą na warsztat. Muszę sprostować CV, bo liczba, która tam stoi, nie jest liczbą systemów.

W CV jest 7 wdrożonych systemów komercyjnych. Było nie siedem systemów, tylko dwa uchwyty, które naprawdę weszły na pojazd klienta. Reszta to wsporniki wewnętrzne, osłona wiązki i jeden maszt, który po pomiarze skróciliśmy i który nie poszedł do powtórnej serii. Nazwanie tego siedmioma systemami jest nadmuchane. Dodatkowo modele w SolidWorkz często nie składają się po przeniesieniu na drugi komputer: wiązania wiszą, a złożenie otwiera się z błędami. Poprawiam to przed warsztatem częściej, niż CV sugeruje.

Tomek jest szybki i nie boi się hali. Maszt po pomiarze skrócił słusznie. Nie jest osobą, której oddam dokumentację seryjną bez sprawdzenia. Do roli, w której CAD ma być na poziomie 5/5 i bez opiekuna, nie mam podstawy go wystawić. Do roli przy uchwytach, z przeglądem prowadzącego, da się go ułożyć, ale nie na podstawie tego zdania o siedmiu systemach."""},
],
"checks": {
"cv_claim": "7 wdrożonych systemów komercyjnych",
"denial": "nie siedem systemów, tylko dwa uchwyty",
"typos": ["SolidWorkz", "Linuxx", "Pytom"],
"diacritics": ["umiejetnosci", "polaczeniach", "sruby"],
"spelling": ["Napewno", "wziąść"],
"synonyms": ["C++17", "CPP", "C plus plus", "Robot Operating System"],
"phones": ["+48 781 305 662", "781-305-662"],
"dates": ["03/2022", "2022-03-01", "marca 2022"],
},
},
]
