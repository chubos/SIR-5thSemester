"""Modele Pydantic v2 z trójkami value/confidence/evidence dla kluczowych cech."""

from __future__ import annotations

from enum import Enum
from typing import Any, Generic, List, Optional, TypeVar, Union

from pydantic import BaseModel, Field, field_validator, model_validator

T = TypeVar("T")


class EvidenceValue(BaseModel, Generic[T]):
    """Trojka: wartosc + pewnosc + cytat zrodlowy."""

    value: Optional[T] = None
    confidence: float = Field(default=0.0, ge=0.0, le=1.0)
    evidence: str = Field(default="", description="Krótki cytat z PDF")

    @field_validator("evidence", mode="before")
    @classmethod
    def _none_to_empty(cls, v: Any) -> str:
        return "" if v is None else str(v)


def EV(
    value: Optional[T] = None,
    confidence: float = 0.0,
    evidence: str = "",
) -> EvidenceValue[T]:
    return EvidenceValue(value=value, confidence=confidence, evidence=evidence)


# --- Enumy (zgodne z zajeciami 1) ---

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


class OpinionKind(str, Enum):
    POSITIVE = "positive"
    NEGATIVE = "negative"
    NEUTRAL = "neutral"


# --- Kat 1: dane podstawowe (plain + kilka EV) ---

class DanePersonalne(BaseModel):
    imie: str = Field(..., min_length=1, max_length=50)
    nazwisko: str = Field(..., min_length=1, max_length=50)
    email: Optional[str] = None
    telefon: Optional[str] = None


class LokalizacjaKandydata(BaseModel):
    miasto_bazowe: Optional[str] = None
    gotowosc_do_relokacji: EvidenceValue[bool] = Field(default_factory=EV)


class StatusKandydata(BaseModel):
    status_zatrudnienia: EvidenceValue[StatusZatrudnienia] = Field(default_factory=EV)
    oczekiwania_pln: EvidenceValue[float] = Field(default_factory=EV)
    okres_wypowiedzenia_dni: EvidenceValue[int] = Field(default_factory=EV)


class Kat1DanePodstawowe(BaseModel):
    personalne: DanePersonalne
    lokalizacja: LokalizacjaKandydata = Field(default_factory=LokalizacjaKandydata)
    status: StatusKandydata = Field(default_factory=StatusKandydata)


# --- Kat 2 ---

class EdukacjaFormalna(BaseModel):
    poziom_wyksztalcenia: EvidenceValue[PoziomWyksztalcenia] = Field(default_factory=EV)
    kierunek_studiow: EvidenceValue[str] = Field(default_factory=EV)
    uczelnia_techniczna: EvidenceValue[bool] = Field(default_factory=EV)


class UprawnieniaZawodowe(BaseModel):
    uprawnienia_sep: EvidenceValue[bool] = Field(default_factory=EV)
    prawo_jazdy_b: EvidenceValue[bool] = Field(default_factory=EV)
    certyfikat_iso26262: EvidenceValue[bool] = Field(default_factory=EV)


class CertyfikatyKompetencyjne(BaseModel):
    certyfikat_scrum: EvidenceValue[bool] = Field(default_factory=EV)
    jezyk_angielski: EvidenceValue[StopienJezyka] = Field(default_factory=EV)
    jezyk_niemiecki: EvidenceValue[StopienJezyka] = Field(default_factory=EV)


class Kat2WyksztalcenieUprawnienia(BaseModel):
    edukacja: EdukacjaFormalna = Field(default_factory=EdukacjaFormalna)
    uprawnienia: UprawnieniaZawodowe = Field(default_factory=UprawnieniaZawodowe)
    certyfikaty: CertyfikatyKompetencyjne = Field(default_factory=CertyfikatyKompetencyjne)


# --- Kat 3 (wszystkie kluczowe = EV) ---

class ProgramowanieAlgorytmy(BaseModel):
    znajomosc_cpp: EvidenceValue[int] = Field(default_factory=EV)
    znajomosc_python: EvidenceValue[int] = Field(default_factory=EV)
    algorytmy_slam: EvidenceValue[int] = Field(default_factory=EV)


class SystemyRobotyki(BaseModel):
    framework_ros2: EvidenceValue[int] = Field(default_factory=EV)
    symulacja_gazebo_isaac: EvidenceValue[int] = Field(default_factory=EV)
    systemy_rtos_linux: EvidenceValue[int] = Field(default_factory=EV)


class SprzetMechatronika(BaseModel):
    cad_solidworks: EvidenceValue[int] = Field(default_factory=EV)
    magistrale_can_ethernet: EvidenceValue[int] = Field(default_factory=EV)
    projektowanie_pcb: EvidenceValue[int] = Field(default_factory=EV)


class Kat3TwardeKompetencje(BaseModel):
    programowanie: ProgramowanieAlgorytmy = Field(default_factory=ProgramowanieAlgorytmy)
    robotyka: SystemyRobotyki = Field(default_factory=SystemyRobotyki)
    sprzet: SprzetMechatronika = Field(default_factory=SprzetMechatronika)


# --- Kat 4 ---

class MobilnoscPoligonowa(BaseModel):
    dyspozycyjnosc_delegacje_proc: EvidenceValue[int] = Field(default_factory=EV)
    praca_w_terenie_poligon: EvidenceValue[bool] = Field(default_factory=EV)
    posiadanie_paszportu: EvidenceValue[bool] = Field(default_factory=EV)


class WarunkiZatrudnienia(BaseModel):
    preferowany_model_pracy: EvidenceValue[ModelPracy] = Field(default_factory=EV)
    preferowana_umowa: EvidenceValue[TypUmowy] = Field(default_factory=EV)
    wymiar_etatu_proc: EvidenceValue[int] = Field(default_factory=EV)


class ElastycznoscCzasowa(BaseModel):
    dyzury_weekendowe: EvidenceValue[bool] = Field(default_factory=EV)
    elastyczne_godziny: EvidenceValue[bool] = Field(default_factory=EV)
    maksymalny_czas_dojazdu_min: EvidenceValue[int] = Field(default_factory=EV)


class Kat4DyspozycyjnoscMobilnosc(BaseModel):
    mobilnosc: MobilnoscPoligonowa = Field(default_factory=MobilnoscPoligonowa)
    warunki: WarunkiZatrudnienia = Field(default_factory=WarunkiZatrudnienia)
    elastycznosc: ElastycznoscCzasowa = Field(default_factory=ElastycznoscCzasowa)


# --- Kat 5 ---

class ProfilOsobowosci(BaseModel):
    typ_mbti: EvidenceValue[TypOsobowosciMBTI] = Field(default_factory=EV)
    otwartosc_na_doswiadczenia: EvidenceValue[int] = Field(default_factory=EV)
    sumiennosc: EvidenceValue[int] = Field(default_factory=EV)


class OdpornoscAdaptacja(BaseModel):
    odpornosc_na_stres: EvidenceValue[int] = Field(default_factory=EV)
    samodzielnosc: EvidenceValue[int] = Field(default_factory=EV)
    praca_w_chaosie: EvidenceValue[int] = Field(default_factory=EV)


class RelacjePrzywodztwo(BaseModel):
    komunikacja_techniczna: EvidenceValue[int] = Field(default_factory=EV)
    asertywnosc: EvidenceValue[int] = Field(default_factory=EV)
    predyspozycje_liderskie: EvidenceValue[int] = Field(default_factory=EV)


class Kat5OsobowoscPsychometria(BaseModel):
    profil: ProfilOsobowosci = Field(default_factory=ProfilOsobowosci)
    odpornosc: OdpornoscAdaptacja = Field(default_factory=OdpornoscAdaptacja)
    relacje: RelacjePrzywodztwo = Field(default_factory=RelacjePrzywodztwo)


# --- Kat 6 ---

class FobieSrodowiskowe(BaseModel):
    lek_wysokosci: EvidenceValue[bool] = Field(default_factory=EV)
    klaustrofobia: EvidenceValue[bool] = Field(default_factory=EV)
    nadwrazliwosc_na_halas: EvidenceValue[bool] = Field(default_factory=EV)


class StanSensoryczny(BaseModel):
    wada_wzroku_brak_stereoskopii: EvidenceValue[bool] = Field(default_factory=EV)
    problemy_z_kregoslupem: EvidenceValue[bool] = Field(default_factory=EV)
    choroba_lokomocyjna: EvidenceValue[bool] = Field(default_factory=EV)


class ZdolnosciMedycznoPrawne(BaseModel):
    zgoda_na_prace_w_nocy: EvidenceValue[bool] = Field(default_factory=EV)
    wazne_orzeczenie_medycyny_pracy: EvidenceValue[bool] = Field(default_factory=EV)
    praca_z_polami_em_wn: EvidenceValue[bool] = Field(default_factory=EV)


class Kat6OgraniczeniaZdrowie(BaseModel):
    fobie: FobieSrodowiskowe = Field(default_factory=FobieSrodowiskowe)
    sensoryka: StanSensoryczny = Field(default_factory=StanSensoryczny)
    zdolnosc_medyczna: ZdolnosciMedycznoPrawne = Field(default_factory=ZdolnosciMedycznoPrawne)


# --- Kat 7 ---

class StazIWdrozenia(BaseModel):
    lata_doswiadczenia_ogolne: EvidenceValue[float] = Field(default_factory=EV)
    lata_doswiadczenia_automotive: EvidenceValue[float] = Field(default_factory=EV)
    wdrozone_systemy_liczba: EvidenceValue[int] = Field(default_factory=EV)


class DorobekMerytoryczny(BaseModel):
    publikacje_lub_patenty: EvidenceValue[int] = Field(default_factory=EV)
    aktywny_github_open_source: EvidenceValue[bool] = Field(default_factory=EV)
    wystapienia_szkolenia: EvidenceValue[bool] = Field(default_factory=EV)


class MetodologiaIntegracja(BaseModel):
    integracja_hw_sw: EvidenceValue[int] = Field(default_factory=EV)
    praca_cleanroom_atex: EvidenceValue[bool] = Field(default_factory=EV)
    udzial_w_projektach_br: EvidenceValue[bool] = Field(default_factory=EV)


class Kat7DoswiadczenieDorobek(BaseModel):
    staz: StazIWdrozenia = Field(default_factory=StazIWdrozenia)
    dorobek: DorobekMerytoryczny = Field(default_factory=DorobekMerytoryczny)
    metodologia: MetodologiaIntegracja = Field(default_factory=MetodologiaIntegracja)


# --- Opinie ---

class OpiniaDokument(BaseModel):
    kind: OpinionKind
    author: Optional[str] = None
    author_role: Optional[str] = None
    sentiment_score: float = Field(default=0.0, ge=-1.0, le=1.0)
    claims: List[str] = Field(default_factory=list)
    contradictions_vs_cv: List[str] = Field(default_factory=list)
    evidence: str = ""
    confidence: float = Field(default=0.5, ge=0.0, le=1.0)


class FlagaNiespojnosci(BaseModel):
    cecha: str
    opis: str
    cv_value: Optional[Any] = None
    opinion_claim: Optional[str] = None
    severity: float = Field(default=0.5, ge=0.0, le=1.0)


class ProfilKandydataExtracted(BaseModel):
    """Profil po ekstrakcji LLM — bez twardych must-have (konflikty -> flagi)."""

    id_kandydata: str
    aplikowana_rola: RolaProjektowa
    realny_profil_zawodowy: Optional[str] = Field(
        default=None,
        description="Krotki opis realnego zawodu, jesli niedopasowany do roli",
    )
    kat1_podstawowe: Kat1DanePodstawowe
    kat2_wyksztalcenie: Kat2WyksztalcenieUprawnienia = Field(
        default_factory=Kat2WyksztalcenieUprawnienia
    )
    kat3_techniczne: Kat3TwardeKompetencje = Field(default_factory=Kat3TwardeKompetencje)
    kat4_dyspozycyjnosc: Kat4DyspozycyjnoscMobilnosc = Field(
        default_factory=Kat4DyspozycyjnoscMobilnosc
    )
    kat5_osobowosc: Kat5OsobowoscPsychometria = Field(
        default_factory=Kat5OsobowoscPsychometria
    )
    kat6_zdrowie: Kat6OgraniczeniaZdrowie = Field(default_factory=Kat6OgraniczeniaZdrowie)
    kat7_doswiadczenie: Kat7DoswiadczenieDorobek = Field(
        default_factory=Kat7DoswiadczenieDorobek
    )
    opinie: List[OpiniaDokument] = Field(default_factory=list)
    flagi_niespojnosci: List[FlagaNiespojnosci] = Field(default_factory=list)
    raw_tech_mentions: List[str] = Field(
        default_factory=list,
        description="Surowe wzmianki o technologiach (przed fuzzy)",
    )
    meta: dict = Field(default_factory=dict)

    @model_validator(mode="after")
    def _check_staz_ranges(self):
        o = self.kat7_doswiadczenie.staz.lata_doswiadczenia_ogolne.value
        a = self.kat7_doswiadczenie.staz.lata_doswiadczenia_automotive.value
        if o is not None and (o < 0 or o > 50):
            raise ValueError("lata_doswiadczenia_ogolne poza zakresem 0-50")
        if a is not None and (a < 0 or a > 50):
            raise ValueError("lata_doswiadczenia_automotive poza zakresem 0-50")
        if o is not None and a is not None and a > o:
            raise ValueError(
                "Niespojnosc: automotive nie moze przekraczac stazu ogolnego"
            )
        for path, ev in _iter_skill_levels(self):
            if ev.value is not None and not (1 <= int(ev.value) <= 5):
                raise ValueError(f"{path}: poziom {ev.value} poza 1-5")
        return self


def _iter_skill_levels(profile: ProfilKandydataExtracted):
    tech = profile.kat3_techniczne
    for name, ev in [
        ("znajomosc_cpp", tech.programowanie.znajomosc_cpp),
        ("znajomosc_python", tech.programowanie.znajomosc_python),
        ("algorytmy_slam", tech.programowanie.algorytmy_slam),
        ("framework_ros2", tech.robotyka.framework_ros2),
        ("symulacja_gazebo_isaac", tech.robotyka.symulacja_gazebo_isaac),
        ("systemy_rtos_linux", tech.robotyka.systemy_rtos_linux),
        ("cad_solidworks", tech.sprzet.cad_solidworks),
        ("magistrale_can_ethernet", tech.sprzet.magistrale_can_ethernet),
        ("projektowanie_pcb", tech.sprzet.projektowanie_pcb),
    ]:
        yield name, ev


def walk_evidence_fields(obj: Any, prefix: str = "") -> List[tuple]:
    """Zwraca liste (sciezka, EvidenceValue) dla calego drzewa."""
    out: List[tuple] = []
    if isinstance(obj, EvidenceValue):
        out.append((prefix or "root", obj))
        return out
    if isinstance(obj, BaseModel):
        for k, v in obj.__dict__.items():
            if k.startswith("_"):
                continue
            path = f"{prefix}.{k}" if prefix else k
            out.extend(walk_evidence_fields(v, path))
    elif isinstance(obj, list):
        for i, item in enumerate(obj):
            out.extend(walk_evidence_fields(item, f"{prefix}[{i}]"))
    return out
