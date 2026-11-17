"""
Systemy Inteligentnej Rekomendacji
Zadanie 1: Definicja ról i architektura danych (Wymagania na ocenę 5.0)

Zawiera:
- 6 kluczowych ról inżynieryjnych
- Taksonomię 63 cech podzieloną na 7 kategorii (po 9 cech każda)
- Matrycę wag i ograniczeń (must-have vs nice-to-have)
- Modele Pydantic v2 z zaawansowaną walidacją spójności
- Przykładowe dane kandydata i test walidacji
"""

import json
from enum import Enum
from typing import List, Optional, Dict
from pydantic import BaseModel, Field, field_validator, model_validator

# =====================================================================
# 1. SŁOWNIKI ENUM DLA DANYCH KATEGORIALNYCH
# =====================================================================

class PoziomWyksztalcenia(str, Enum):
    BRAK = "brak"
    INZYNIER = "inzynier"
    MAGISTER = "magister"
    DOKTOR = "doktor"

class StopienJezyka(str, Enum):
    A1 = "A1"
    A2 = "A2"
    B1 = "B1"
    B2 = "B2"
    C1 = "C1"
    C2 = "C2"

class StatusZatrudnienia(str, Enum):
    ZATRUDNIONY = "zatrudniony"
    DOSTEPNY_OD_ZARAZ = "dostepny_od_zaraz"
    WYPOWIEDZENIE = "okres_wypowiedzenia"

class ModelPracy(str, Enum):
    STACJONARNA = "stacjonarna"
    HYBRYDOWA = "hybrydowa"
    ZDALNA = "zdalna"

class TypUmowy(str, Enum):
    UOP = "UoP"
    B2B = "B2B"
    UZ = "UZ"

class TypOsobowosciMBTI(str, Enum):
    INTJ = "INTJ"
    INTP = "INTP"
    ENTJ = "ENTJ"
    ENTP = "ENTP"
    INFJ = "INFJ"
    INFP = "INFP"
    ENFJ = "ENFJ"
    ENFP = "ENFP"
    ISTJ = "ISTJ"
    ISFJ = "ISFJ"
    ESTJ = "ESTJ"
    ESFJ = "ESFJ"
    ISTP = "ISTP"
    ISFP = "ISFP"
    ESTP = "ESTP"
    ESFP = "ESFP"

class RolaProjektowa(str, Enum):
    INZYNIER_ROS = "Inżynier ROS"
    KONSTRUKTOR_MECHANIK = "Konstruktor Mechanik"
    INZYNIER_SAFETY = "Inżynier Safety / ISO 26262"
    INZYNIER_TESTOW = "Inżynier Integracji i Testów Poligonowych"
    ARCHITEKT_SYSTEMOWY = "Architekt Systemowy Autonomii"
    INZYNIER_EMBEDDED = "Inżynier Systemów Wbudowanych"

# =====================================================================
# 2. DEFINICJA 7 KATEGORII CECH (DOKŁADNIE 63 CECHY, PO 9 NA KATEGORIĘ)
# =====================================================================

# Kategoria 1: Dane podstawowe (9 cech)
class DanePersonalne(BaseModel):
    imie: str = Field(..., min_length=2, max_length=50, description="Imię kandydata")
    nazwisko: str = Field(..., min_length=2, max_length=50, description="Nazwisko kandydata")
    email: str = Field(..., pattern=r"^[\w\.-]+@[\w\.-]+\.\w+$", description="Adres e-mail")
    telefon: str = Field(..., pattern=r"^\+?[0-9]{9,15}$", description="Numer telefonu kontaktowego")

class LokalizacjaKandydata(BaseModel):
    miasto_bazowe: str = Field(..., min_length=2, description="Miasto zamieszkania")
    gotowosc_do_relokacji: bool = Field(..., description="Gotowość do relokacji")

class StatusKandydata(BaseModel):
    status_zatrudnienia: StatusZatrudnienia = Field(..., description="Aktualny status zawodowy")
    oczekiwania_pln: float = Field(..., ge=3000.0, le=100000.0, description="Oczekiwania finansowe brutto PLN")
    okres_wypowiedzenia_dni: int = Field(..., ge=0, le=180, description="Długość okresu wypowiedzenia w dniach")

class Kat1DanePodstawowe(BaseModel):
    personalne: DanePersonalne
    lokalizacja: LokalizacjaKandydata
    status: StatusKandydata

# Kategoria 2: Wykształcenie i uprawnienia (9 cech)
class EdukacjaFormalna(BaseModel):
    poziom_wyksztalcenia: PoziomWyksztalcenia = Field(..., description="Poziom ukończonych studiów")
    kierunek_studiow: str = Field(..., description="Ukończony kierunek studiów")
    uczelnia_techniczna: bool = Field(..., description="Czy uczelnia techniczna")

class UprawnieniaZawodowe(BaseModel):
    uprawnienia_sep: bool = Field(..., description="Uprawnienia SEP do 1 kV")
    prawo_jazdy_b: bool = Field(..., description="Prawo jazdy kat. B")
    certyfikat_iso26262: bool = Field(..., description="Certyfikat ISO 26262 Functional Safety")

class CertyfikatyKompetencyjne(BaseModel):
    certyfikat_scrum: bool = Field(..., description="Certyfikacja z metodyk zwinnych Agile/Scrum")
    jezyk_angielski: StopienJezyka = Field(..., description="Biegłość w języku angielskim")
    jezyk_niemiecki: StopienJezyka = Field(..., description="Biegłość w języku niemieckim")

class Kat2WyksztalcenieUprawnienia(BaseModel):
    edukacja: EdukacjaFormalna
    uprawnienia: UprawnieniaZawodowe
    certyfikaty: CertyfikatyKompetencyjne

# Kategoria 3: Twarde kompetencje techniczne (9 cech, skale 1-5)
class ProgramowanieAlgorytmy(BaseModel):
    znajomosc_cpp: int = Field(..., ge=1, le=5, description="Nowoczesny C++ (C++17/20)")
    znajomosc_python: int = Field(..., ge=1, le=5, description="Python 3 i ekosystem naukowy")
    algorytmy_slam: int = Field(..., ge=1, le=5, description="Algorytmy estymacji stanu i SLAM")

class SystemyRobotyki(BaseModel):
    framework_ros2: int = Field(..., ge=1, le=5, description="Architektura ROS 2 i DDS")
    symulacja_gazebo_isaac: int = Field(..., ge=1, le=5, description="Symulacje fizyczne Gazebo/Isaac Sim")
    systemy_rtos_linux: int = Field(..., ge=1, le=5, description="Systemy Linux RT / RTOS")

class SprzetMechatronika(BaseModel):
    cad_solidworks: int = Field(..., ge=1, le=5, description="Modelowanie CAD 3D SolidWorks")
    magistrale_can_ethernet: int = Field(..., ge=1, le=5, description="Magistrale CAN/CAN-FD i Automotive Ethernet")
    projektowanie_pcb: int = Field(..., ge=1, le=5, description="Projektowanie płytek PCB Altium Designer")

class Kat3TwardeKompetencje(BaseModel):
    programowanie: ProgramowanieAlgorytmy
    robotyka: SystemyRobotyki
    sprzet: SprzetMechatronika

# Kategoria 4: Dyspozycyjność i mobilność (9 cech)
class MobilnoscPoligonowa(BaseModel):
    dyspozycyjnosc_delegacje_proc: int = Field(..., ge=0, le=100, description="Dopuszczalny udział delegacji w %")
    praca_w_terenie_poligon: bool = Field(..., description="Zgoda na pracę na poligonie")
    posiadanie_paszportu: bool = Field(..., description="Ważny paszport")

class WarunkiZatrudnienia(BaseModel):
    preferowany_model_pracy: ModelPracy = Field(..., description="Model pracy (stacjonarna/hybrydowa/zdalna)")
    preferowana_umowa: TypUmowy = Field(..., description="Preferowana forma kontraktu")
    wymiar_etatu_proc: int = Field(..., ge=20, le=100, description="Wymiar etatu w %")

class ElastycznoscCzasowa(BaseModel):
    dyzury_weekendowe: bool = Field(..., description="Gotowość do dyżurów weekendowych")
    elastyczne_godziny: bool = Field(..., description="Elastyczne godziny rozpoczęcia pracy")
    maksymalny_czas_dojazdu_min: int = Field(..., ge=0, le=240, description="Maksymalny dojazd w minutach")

class Kat4DyspozycyjnoscMobilnosc(BaseModel):
    mobilnosc: MobilnoscPoligonowa
    warunki: WarunkiZatrudnienia
    elastycznosc: ElastycznoscCzasowa

# Kategoria 5: Cechy osobowości / psychometria (9 cech)
class ProfilOsobowosci(BaseModel):
    typ_mbti: TypOsobowosciMBTI = Field(..., description="Typ osobowości według MBTI")
    otwartosc_na_doswiadczenia: int = Field(..., ge=1, le=5, description="Otwartość na nowe doświadczenia")
    sumiennosc: int = Field(..., ge=1, le=5, description="Sumienność i dbałość o szczegóły")

class OdpornoscAdaptacja(BaseModel):
    odpornosc_na_stres: int = Field(..., ge=1, le=5, description="Odporność na stres i presję czasu")
    samodzielnosc: int = Field(..., ge=1, le=5, description="Samodzielność w podejmowaniu decyzji")
    praca_w_chaosie: int = Field(..., ge=1, le=5, description="Tolerancja niejednoznaczności")

class RelacjePrzywodztwo(BaseModel):
    komunikacja_techniczna: int = Field(..., ge=1, le=5, description="Precyzja komunikacji technicznej")
    asertywnosc: int = Field(..., ge=1, le=5, description="Asertywność i obrona standardów jakości")
    predyspozycje_liderskie: int = Field(..., ge=1, le=5, description="Zdolności mentoringowe i liderskie")

class Kat5OsobowoscPsychometria(BaseModel):
    profil: ProfilOsobowosci
    odpornosc: OdpornoscAdaptacja
    relacje: RelacjePrzywodztwo

# Kategoria 6: Ograniczenia / zdrowie / fobie (9 cech)
class FobieSrodowiskowe(BaseModel):
    lek_wysokosci: bool = Field(..., description="Lęk wysokości powyżej 3 metrów")
    klaustrofobia: bool = Field(..., description="Klaustrofobia / ciasne przestrzenie")
    nadwrazliwosc_na_halas: bool = Field(..., description="Nadwrażliwość na hałas przemysłowy")

class StanSensoryczny(BaseModel):
    wada_wzroku_brak_stereoskopii: bool = Field(..., description="Zaburzenia widzenia przestrzennego")
    problemy_z_kregoslupem: bool = Field(..., description="Schorzenia wykluczające dźwiganie")
    choroba_lokomocyjna: bool = Field(..., description="Choroba lokomocyjna (testy w pojeździe)")

class ZdolnosciMedycznoPrawne(BaseModel):
    zgoda_na_prace_w_nocy: bool = Field(..., description="Brak przeciwwskazań do pracy w nocy")
    wazne_orzeczenie_medycyny_pracy: bool = Field(..., description="Aktualne orzeczenie medycyny pracy")
    praca_z_polami_em_wn: bool = Field(..., description="Brak przeciwwskazań do pracy z polami EM i WN")

class Kat6OgraniczeniaZdrowie(BaseModel):
    fobie: FobieSrodowiskowe
    sensoryka: StanSensoryczny
    zdolnosc_medyczna: ZdolnosciMedycznoPrawne

# Kategoria 7: Doświadczenie aplikacyjne i dorobek (9 cech)
class StazIWdrozenia(BaseModel):
    lata_doswiadczenia_ogolne: float = Field(..., ge=0.0, le=50.0, description="Ogólny staż inżynierski w latach")
    lata_doswiadczenia_automotive: float = Field(..., ge=0.0, le=50.0, description="Staż w automotive/robotyce mobilnej")
    wdrozone_systemy_liczba: int = Field(..., ge=0, le=100, description="Liczba wdrożonych komercyjnie systemów")

class DorobekMerytoryczny(BaseModel):
    publikacje_lub_patenty: int = Field(..., ge=0, le=100, description="Liczba publikacji lub patentów")
    aktywny_github_open_source: bool = Field(..., description="Aktywny profil GitHub / Open Source")
    wystapienia_szkolenia: bool = Field(..., description="Doświadczenie prelegenckie lub szkoleniowe")

class MetodologiaIntegracja(BaseModel):
    integracja_hw_sw: int = Field(..., ge=1, le=5, description="Doświadczenie w integracji HW/SW")
    praca_cleanroom_atex: bool = Field(..., description="Doświadczenie w strefach cleanroom lub ATEX")
    udzial_w_projektach_br: bool = Field(..., description="Udział w projektach badawczo-rozwojowych (B+R)")

class Kat7DoswiadczenieDorobek(BaseModel):
    staz: StazIWdrozenia
    dorobek: DorobekMerytoryczny
    metodologia: MetodologiaIntegracja

# =====================================================================
# 3. GŁÓWNY MODEL KANDYDATA Z REGUŁAMI WALIDACJI SPÓJNOŚCI
# =====================================================================

class ProfilKandydata(BaseModel):
    id_kandydata: str = Field(..., description="Unikalny identyfikator kandydata")
    aplikowana_rola: RolaProjektowa = Field(..., description="Aplikowana rola inżynieryjna")
    kat1_podstawowe: Kat1DanePodstawowe
    kat2_wyksztalcenie: Kat2WyksztalcenieUprawnienia
    kat3_techniczne: Kat3TwardeKompetencje
    kat4_dyspozycyjnosc: Kat4DyspozycyjnoscMobilnosc
    kat5_osobowosc: Kat5OsobowoscPsychometria
    kat6_zdrowie: Kat6OgraniczeniaZdrowie
    kat7_doswiadczenie: Kat7DoswiadczenieDorobek

    @model_validator(mode="after")
    def waliduj_spojnosc_i_kryteria_brzegowe(self):
        # 1. Walidacja spójności stażu pracy
        if self.kat7_doswiadczenie.staz.lata_doswiadczenia_automotive > self.kat7_doswiadczenie.staz.lata_doswiadczenia_ogolne:
            raise ValueError(
                "Niespójność danych: Doświadczenie w automotive/robotyce nie może przekraczać łącznego stażu ogólnego."
            )

        # 2. Walidacja wymagań Must-Have dla Inżyniera Testów Poligonowych
        if self.aplikowana_rola == RolaProjektowa.INZYNIER_TESTOW:
            if not self.kat2_wyksztalcenie.uprawnienia.prawo_jazdy_b:
                raise ValueError("Must-Have niespełniony: Inżynier Testów Poligonowych musi posiadać prawo jazdy kat. B.")
            if not self.kat4_dyspozycyjnosc.mobilnosc.praca_w_terenie_poligon:
                raise ValueError("Must-Have niespełniony: Wymagana gotowość do pracy w terenie poligonowym.")
            if self.kat6_zdrowie.sensoryka.choroba_lokomocyjna:
                raise ValueError("Dyskwalifikacja: Inżynier Testów Poligonowych nie może cierpieć na chorobę lokomocyjną.")

        # 3. Walidacja wymagań Must-Have dla Inżyniera Safety
        if self.aplikowana_rola == RolaProjektowa.INZYNIER_SAFETY:
            if not self.kat2_wyksztalcenie.uprawnienia.certyfikat_iso26262:
                raise ValueError("Must-Have niespełniony: Inżynier Safety musi posiadać certyfikat ISO 26262.")
            if self.kat7_doswiadczenie.staz.lata_doswiadczenia_automotive < 2.0:
                raise ValueError("Must-Have niespełniony: Wymagane minimum 2 lata doświadczenia w automotive.")

        # 4. Walidacja wymagań Must-Have dla Inżyniera ROS
        if self.aplikowana_rola == RolaProjektowa.INZYNIER_ROS:
            if self.kat3_techniczne.programowanie.znajomosc_cpp < 4:
                raise ValueError("Must-Have niespełniony: Inżynier ROS wymaga znajomości C++ na poziomie minimum 4.")
            if self.kat3_techniczne.robotyka.framework_ros2 < 4:
                raise ValueError("Must-Have niespełniony: Wymagana znajomość ROS 2 na poziomie minimum 4.")

        return self

# =====================================================================
# 4. SILNIK SCORINGU I MATRYCA WAG (0.0 - 1.0)
# =====================================================================

MATRYCA_WAG: Dict[RolaProjektowa, Dict[str, float]] = {
    RolaProjektowa.INZYNIER_ROS: {
        "znajomosc_cpp": 0.95,
        "framework_ros2": 1.00,
        "algorytmy_slam": 0.90,
        "znajomosc_python": 0.85,
        "symulacja_gazebo_isaac": 0.75,
        "systemy_rtos_linux": 0.80,
    },
    RolaProjektowa.KONSTRUKTOR_MECHANIK: {
        "cad_solidworks": 1.00,
        "integracja_hw_sw": 0.75,
        "znajomosc_cpp": 0.10,
        "framework_ros2": 0.20,
    },
    RolaProjektowa.INZYNIER_SAFETY: {
        "certyfikat_iso26262": 1.00,
        "lata_doswiadczenia_automotive": 0.90,
        "systemy_rtos_linux": 0.65,
    },
    RolaProjektowa.INZYNIER_TESTOW: {
        "praca_w_terenie_poligon": 1.00,
        "prawo_jazdy_b": 1.00,
        "integracja_hw_sw": 0.85,
        "dyspozycyjnosc_delegacje_proc": 0.80,
    },
    RolaProjektowa.ARCHITEKT_SYSTEMOWY: {
        "lata_doswiadczenia_automotive": 0.95,
        "wdrozone_systemy_liczba": 0.90,
        "znajomosc_cpp": 0.85,
        "framework_ros2": 0.80,
    },
    RolaProjektowa.INZYNIER_EMBEDDED: {
        "znajomosc_cpp": 0.90,
        "magistrale_can_ethernet": 0.95,
        "projektowanie_pcb": 0.90,
        "systemy_rtos_linux": 0.85,
    }
}

# =====================================================================
# 5. PRZYKŁADOWY KANDYDAT I URUCHOMIENIE
# =====================================================================

def stworz_przykladowy_profil() -> ProfilKandydata:
    return ProfilKandydata(
        id_kandydata="CAND-AUTONOMY-2026-001",
        aplikowana_rola=RolaProjektowa.INZYNIER_ROS,
        kat1_podstawowe=Kat1DanePodstawowe(
            personalne=DanePersonalne(
                imie="Piotr",
                nazwisko="Nowak",
                email="piotr.nowak@autonomy-systems.pl",
                telefon="+48601234567"
            ),
            lokalizacja=LokalizacjaKandydata(
                miasto_bazowe="Kraków",
                gotowosc_do_relokacji=False
            ),
            status=StatusKandydata(
                status_zatrudnienia=StatusZatrudnienia.WYPOWIEDZENIE,
                oczekiwania_pln=19500.0,
                okres_wypowiedzenia_dni=30
            )
        ),
        kat2_wyksztalcenie=Kat2WyksztalcenieUprawnienia(
            edukacja=EdukacjaFormalna(
                poziom_wyksztalcenia=PoziomWyksztalcenia.MAGISTER,
                kierunek_studiow="Automatyka i Robotyka",
                uczelnia_techniczna=True
            ),
            uprawnienia=UprawnieniaZawodowe(
                uprawnienia_sep=True,
                prawo_jazdy_b=True,
                certyfikat_iso26262=False
            ),
            certyfikaty=CertyfikatyKompetencyjne(
                certyfikat_scrum=True,
                jezyk_angielski=StopienJezyka.C1,
                jezyk_niemiecki=StopienJezyka.B1
            )
        ),
        kat3_techniczne=Kat3TwardeKompetencje(
            programowanie=ProgramowanieAlgorytmy(
                znajomosc_cpp=5,
                znajomosc_python=5,
                algorytmy_slam=4
            ),
            robotyka=SystemyRobotyki(
                framework_ros2=5,
                symulacja_gazebo_isaac=4,
                systemy_rtos_linux=4
            ),
            sprzet=SprzetMechatronika(
                cad_solidworks=2,
                magistrale_can_ethernet=4,
                projektowanie_pcb=2
            )
        ),
        kat4_dyspozycyjnosc=Kat4DyspozycyjnoscMobilnosc(
            mobilnosc=MobilnoscPoligonowa(
                dyspozycyjnosc_delegacje_proc=30,
                praca_w_terenie_poligon=True,
                posiadanie_paszportu=True
            ),
            warunki=WarunkiZatrudnienia(
                preferowany_model_pracy=ModelPracy.HYBRYDOWA,
                preferowana_umowa=TypUmowy.B2B,
                wymiar_etatu_proc=100
            ),
            elastycznosc=ElastycznoscCzasowa(
                dyzury_weekendowe=False,
                elastyczne_godziny=True,
                maksymalny_czas_dojazdu_min=45
            )
        ),
        kat5_osobowosc=Kat5OsobowoscPsychometria(
            profil=ProfilOsobowosci(
                typ_mbti=TypOsobowosciMBTI.INTJ,
                otwartosc_na_doswiadczenia=5,
                sumiennosc=4
            ),
            odpornosc=OdpornoscAdaptacja(
                odpornosc_na_stres=4,
                samodzielnosc=5,
                praca_w_chaosie=3
            ),
            relacje=RelacjePrzywodztwo(
                komunikacja_techniczna=4,
                asertywnosc=4,
                predyspozycje_liderskie=3
            )
        ),
        kat6_zdrowie=Kat6OgraniczeniaZdrowie(
            fobie=FobieSrodowiskowe(
                lek_wysokosci=False,
                klaustrofobia=False,
                nadwrazliwosc_na_halas=False
            ),
            sensoryka=StanSensoryczny(
                wada_wzroku_brak_stereoskopii=False,
                problemy_z_kregoslupem=False,
                choroba_lokomocyjna=False
            ),
            zdolnosc_medyczna=ZdolnosciMedycznoPrawne(
                zgoda_na_prace_w_nocy=True,
                wazne_orzeczenie_medycyny_pracy=True,
                praca_z_polami_em_wn=True
            )
        ),
        kat7_doswiadczenie=Kat7DoswiadczenieDorobek(
            staz=StazIWdrozenia(
                lata_doswiadczenia_ogolne=6.5,
                lata_doswiadczenia_automotive=4.5,
                wdrozone_systemy_liczba=3
            ),
            dorobek=DorobekMerytoryczny(
                publikacje_lub_patenty=1,
                aktywny_github_open_source=True,
                wystapienia_szkolenia=False
            ),
            metodologia=MetodologiaIntegracja(
                integracja_hw_sw=4,
                praca_cleanroom_atex=False,
                udzial_w_projektach_br=True
            )
        )
    )

if __name__ == "__main__":
    kandydat = stworz_przykladowy_profil()
    print("=" * 60)
    print("WALIDACJA PYDANTIC V2 ZAKOŃCZONA POMYŚLNIE!")
    print(f"Kandydat: {kandydat.kat1_podstawowe.personalne.imie} {kandydat.kat1_podstawowe.personalne.nazwisko}")
    print(f"Aplikowana rola: {kandydat.aplikowana_rola.value}")
    print(f"Kompetencje kluczowe: ROS 2 = {kandydat.kat3_techniczne.robotyka.framework_ros2}/5, C++ = {kandydat.kat3_techniczne.programowanie.znajomosc_cpp}/5")
    print("=" * 60)
