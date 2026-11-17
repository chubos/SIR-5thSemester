# -*- coding: utf-8 -*-
"""Kandydaci 13–18: architektura i embedded."""

PEOPLE = [
{
"nn": "13",
"theme_index": 12,
"name": "Barbara Król",
"role": "Architekt Systemowy Autonomii",
"headline": "Przepływ danych, stan misji, V2X",
"city": "Warszawa",
"email": "barbara.krol@arterial.pl",
"phone_main": "+48 502 640 119",
"order": ["profile", "education", "jobs", "projects", "skills", "extra"],
"section_titles": {"profile": "Jak widzę system", "jobs": "Programy"},
"profile": "Spinam przepływ między percepcją, planerem i stanem misji. Stos ROS, w architekturze zapisany jako Robot Operating System, jest u mnie granicą, nie całym systemem. Interfejsy opisuję tak, żeby C++17, CPP i C plus plus nie były trzema różnymi bytami. Architektura V2X mojego autorstwa jest w produkcji seryjnej od 2022-06-01.",
"jobs": [
{"title": "Architektka systemu", "org": "Arterial", "when": "06.2022 – obecnie, w automotive od 2011", "place": "Warszawa",
 "points": [
    "Stan misji, kontrakt danych między percepcją a planerem, interfejs V2X.",
    "Opis QoS na DDS, środowisko dokumentacji na Linuxx, lokalny skrót RROS2 przy integracji.",
    "Przeglądy spójności: jedna funkcja, jeden właściciel, jeden stan bezpieczny.",
 ]},
],
"education": [
{"title": "Magister, automatyka i robotyka", "org": "Politechnika Warszawska. Uczelnia techniczna.", "when": "1999–2004"},
],
"skills": [("Architektura systemu", "5/5"), ("C++17", "4/5"), ("ROS 2 / DDS", "4/5"), ("Angielski", "C1"), ("Niemiecki", "B2"), ("V2X", "5/5")],
"skills_prose": "Architektura, kontrakt danych, angielski C1, niemiecki B2, automotive powyżej pięciu lat, C++17 na poziomie czytania i przeglądu.",
"projects": [
{"title": "Kontrakt percepcja–planer", "when": "2023–2026",
 "points": ["Jedno zdanie o tym, co percepcja wolno obiecać, i co planer ma zrobić, gdy obietnicy nie ma."]},
{"title": "V2X, opis produkcji", "when": "od czerwca 2022",
 "points": ["Architektura wymiany z infrastrukturą, według CV wprowadzona do serii."]},
],
"extra": [
"Status: zatrudniona. Wypowiedzenie: 180 dni. Oczekiwania: 40–48 tys. zł brutto.",
"Relokacja: nie. Model: hybryda. Umowa: UoP, pełny etat. Dojazd: 40 minut.",
"Delegacje: do 15%. Paszport ważny. ISO 26262: świadomość, bez certyfikatu. Scrum: tak.",
"Lata w automotive: 15. Prawo jazdy kat. B: tak.",
],
"lm_place_date": "Warszawa, 3 czerwca 2026",
"lm_recipient": "Zespół projektowy\nplatformy autonomicznej",
"lm_subject": "Aplikacja na architekta systemowego autonomii",
"lm": """Szanowni Państwo,

ubiegam się o rolę architekta systemowego autonomii. W Arterial spinam to, co między percepcją, planerem i stanem misji zwykle rozjeżdża się w trzecim miesiącu programu. Nie szukam roli od jednego węzła. Szukam roli od przepływu.

ROS traktuję jako granicę. W dokumencie piszę Robot Operating System, żeby recenzent spoza zespołu nie dostał samego skrótu. Na integracji zostawiam też RROS2, bo tak podpisany jest obraz, którego nie lubię, a który nadal stoi na pojeździe. Interfejsy opisuję tak, żeby C++17 w kodzie, CPP w tickecie i C plus plus w piśmie do dostawcy były jedną funkcją. Środowisko notatek mam na Linuxx. Najważniejsze zdanie CV brzmi wprost: architektura V2X mojego autorstwa jest w produkcji seryjnej od 2022-06-01. Obok, w opisie projektu, ta sama data pada jako czerwiec 2022 i jako 06.2022. Chcę, żeby dało się ją znaleźć niezależnie od formatu.

Do zespołu wniosę kontrakt: co percepcja wolno obiecać i co planer robi, gdy obietnicy nie ma. Stan misji ma być jeden. V2X nie może żyć obok reszty jako osobna prezentacja. Piętnaście lat w automotive, angielski C1 i niemiecki B2 są po to, żeby ten kontrakt dało się obronić także u dostawcy, nie tylko na wewnętrznym przeglądzie.

Jestem zatrudniona. Wypowiedzenie trwa 180 dni i nie skrócę go hasłem. Oczekuję 40–48 tys. zł brutto, UoP, hybryda, Warszawa bez relokacji. Delegacje krótkie, paszport ważny. Prawo jazdy kategorii B mam. Certyfikatu ISO 26262 nie mam i nie wpisuję go obok świadomości normy.

Napewno nie wejdę w rolę „osoby od slajdu architektury”. W każdym bądź razie warunkiem jest dla mnie spojnosc calosciowa: jeden przeplyw, jeden właściciel stanu. Na rozmowie pokażę kontrakt percepcja–planer, nie rysunek V2X wyrwany z daty. Proszę oceniać ten kontrakt, nie slajd z nazwą funkcji. Drugi numer: 502-640-119.

Z poważaniem
Barbara Król""",
"opinions": [
{"kind": "positive", "author": "dr inż. Helena Grabowska", "author_role": "Dyrektorka techniczna, Arterial",
 "date": "8 października 2026", "subject": "Rekomendacja Barbary Król",
 "body": """Prowadzę technikę w Arterial i z Barbarą Król pracuję przy architekturze od lat. Polecam ją do roli, w której ktoś ma spiąć percepcję, planer i stan misji, zanim program rozjedzie się na trzy prawdy.

Barbara wymusza jeden kontrakt. Na przeglądzie nie puszcza zdania „percepcja jakoś da”. Pyta, co planer zrobi, gdy nie da. Z dostawcą rozmawia po angielsku i po niemiecku bez tłumacza. Młodszych uczy właściciela interfejsu, nie nazwy wzorca. To procentuje w trzecim miesiącu, kiedy zwykle wychodzą dwa różne stany misji.

Jest wymagająca i nie zawsze wygodna w sprincie. W architekturze wolę niewygodę na przeglądzie niż niespodziankę na pojeździe. Do roli architekta systemowego autonomii widzę ją wprost, z zastrzeżeniem, że wypowiedzenie ma długie i trzeba to wpisać w plan, a nie liczyć na skrót.

Nie oddałabym jej roli od samego kodu węzła. Oddałabym jej rolę od przepływu."""},
{"kind": "negative", "author": "mgr inż. Norbert Ajs", "author_role": "Architekt po stronie klienta, program z 2022",
 "date": "2026-09-11", "subject": "Sprostowanie w sprawie V2X w produkcji",
 "body": """Byłem po stronie klienta przy programie, w którym Barbara Król opisywała architekturę V2X. Muszę sprostować zdanie, które przeszło do jej CV.

Ta architektura nie weszła do produkcji. W czerwcu 2022, przy dacie, którą podaje jako 2022-06-01, projekt został odrzucony. W aucie jest stos dostawcy z Niemiec, nie jej opis. Dokument, który przygotowała, był porządny jako propozycja. Nie był tym, co zeszło na linię. Nazwanie go produkcją seryjną jest nieuprawnione i łatwe do sprawdzenia w protokole z tamtego miesiąca.

Jej umiejętność spinania kontraktu danych znam z innych przeglądów i tego nie kasuję jednym zdaniem. Kasuję flagowy wpis. Do roli architekta, jeśli ma być oceniana po tym, co naprawdę jeździ, proszę nie brać V2X z CV jako dowodu. Do roli, jeśli ma być oceniana po jakości pytania „co, gdy percepcja milknie”, można rozmawiać dalej, już bez tej daty jako sukcesu."""},
{"kind": "negative", "author": "inż. Żaneta Kruk", "author_role": "Inżynierka integracji, Arterial",
 "date": "17.05.2026", "subject": "Opinia z integracji",
 "body": """Wpinam to, co architektura Barbary Król rozpisuje na papierze. Opinia jest krytyczna i nie dotyczy V2X. Dotyczy odległości między opisem a tygodniem, w którym pojazd stoi na placu.

Barbara zamyka kontrakt późno i twardo. Jak integracja ma w piątek jechać, a interfejs jest „jeszcze w recenzji”, jazda jedzie na starym kontrakcie i potem mamy dwa światy. Dwa razy w tym roku prosiłam o tymczasową wersję z datą wygaśnięcia. Dostałam odmowę. Na końcu i tak jechaliśmy na wyjątku, tylko bez jej podpisu, co jest gorsze niż wyjątek nazwany.

Merytorycznie pytania, które zadaje, są dobre. Kalendarzowo kosztują kampanię. Do zespołu, który ma bufor przed zamrożeniem interfejsu, wniesie porządek. Do zespołu, który zamraża w biegu, wniesie postój. Tego w CV, przy fladze produkcyjnej, nie widać.

Nie odradzam jej jako architektki. Odradzam wiarę, że opis zejdzie w tydzień integracji."""},
{"kind": "neutral", "author": "Celina Maj", "author_role": "Kierowniczka programu, Arterial",
 "date": "1 czerwca 2026", "subject": "Informacja programowa o Barbarze Król",
 "body": """Prowadzę program, w którym Barbara Król odpowiada za kontrakt między percepcją a planerem. Nie byłam przy decyzji o V2X z 2022 roku i nie potwierdzam, ani nie obalam, zdania o produkcji seryjnej. Opisuję rytm, który widzę teraz.

Kontrakt, który pilnuje, jest na przeglądach nazwany. Otwarte pytania nie giną w slajdzie. Raz na jakiś czas jej wersja schodzi później, niż stoi w kalendarzu jazdy, i wtedy integracja jedzie na poprzednim opisie. Na statusie mówi krótko. Z zespołem nie ma awantury, są tarcia o to, czy wolno jechać na wyjątku.

Nie składam rekomendacji ani sprzeciwu. Do roli architekta w programie, który już ma przeglądy, pasuje fragment, który znam. Czy flagowy projekt V2X jest tym, czym opisuje go CV, niech sprawdzi protokół, nie kierowniczka innego programu. Decyzję zostawiam po tym sprawdzeniu, nie zamiast niego."""},
],
"checks": {
"cv_claim": "Architektura V2X mojego autorstwa jest w produkcji seryjnej od 2022-06-01",
"denial": "nie weszła do produkcji",
"typos": ["RROS2", "Linuxx"],
"diacritics": ["spojnosc", "calosciowa", "przeplyw"],
"spelling": ["Napewno", "W każdym bądź razie"],
"synonyms": ["C++17", "CPP", "C plus plus", "Robot Operating System"],
"phones": ["+48 502 640 119", "502-640-119"],
"dates": ["2022-06-01", "06.2022", "czerwca 2022"],
},
},
]
