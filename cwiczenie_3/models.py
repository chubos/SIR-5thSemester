"""Modele Pydantic: kazda kluczowa cecha to trojka value / confidence / evidence."""

from __future__ import annotations

from enum import Enum
from typing import Any, Generic, List, Optional, TypeVar

from pydantic import BaseModel, Field, field_validator, model_validator

T = TypeVar("T")


class EvidenceValue(BaseModel, Generic[T]):
    value: Optional[T] = None
    confidence: float = Field(default=0.0, ge=0.0, le=1.0)
    evidence: str = ""

    @field_validator("evidence", mode="before")
    @classmethod
    def _empty(cls, v: Any) -> str:
        return "" if v is None else str(v)


def EV(value=None, confidence=0.0, evidence="") -> EvidenceValue:
    return EvidenceValue(value=value, confidence=confidence, evidence=evidence)


class RolaProjektowa(str, Enum):
    ROS = "In\u017cynier ROS"
    MECHANIK = "Konstruktor Mechanik"
    SAFETY = "In\u017cynier Safety / ISO 26262"
    TESTY = "In\u017cynier Integracji i Test\u00f3w Poligonowych"
    ARCHITEKT = "Architekt Systemowy Autonomii"
    EMBEDDED = "In\u017cynier System\u00f3w Wbudowanych"


class OpinionKind(str, Enum):
    POSITIVE = "positive"
    NEGATIVE = "negative"
    NEUTRAL = "neutral"


# --- 7 kategorii, po 9 cech ---

class Kat1(BaseModel):
    imie: str
    nazwisko: str
    email: Optional[str] = None
    telefon: Optional[str] = None
    miasto_bazowe: Optional[str] = None
    gotowosc_do_relokacji: EvidenceValue[bool] = Field(default_factory=EV)
    status_zatrudnienia: EvidenceValue[str] = Field(default_factory=EV)
    oczekiwania_pln: EvidenceValue[float] = Field(default_factory=EV)
    okres_wypowiedzenia_dni: EvidenceValue[int] = Field(default_factory=EV)


class Kat2(BaseModel):
    poziom_wyksztalcenia: EvidenceValue[str] = Field(default_factory=EV)
    kierunek_studiow: EvidenceValue[str] = Field(default_factory=EV)
    uczelnia_techniczna: EvidenceValue[bool] = Field(default_factory=EV)
    uprawnienia_sep: EvidenceValue[bool] = Field(default_factory=EV)
    prawo_jazdy_b: EvidenceValue[bool] = Field(default_factory=EV)
    certyfikat_iso26262: EvidenceValue[bool] = Field(default_factory=EV)
    certyfikat_scrum: EvidenceValue[bool] = Field(default_factory=EV)
    jezyk_angielski: EvidenceValue[str] = Field(default_factory=EV)
    jezyk_niemiecki: EvidenceValue[str] = Field(default_factory=EV)


class Kat3(BaseModel):
    znajomosc_cpp: EvidenceValue[int] = Field(default_factory=EV)
    znajomosc_python: EvidenceValue[int] = Field(default_factory=EV)
    algorytmy_slam: EvidenceValue[int] = Field(default_factory=EV)
    framework_ros2: EvidenceValue[int] = Field(default_factory=EV)
    symulacja_gazebo_isaac: EvidenceValue[int] = Field(default_factory=EV)
    systemy_rtos_linux: EvidenceValue[int] = Field(default_factory=EV)
    cad_solidworks: EvidenceValue[int] = Field(default_factory=EV)
    magistrale_can_ethernet: EvidenceValue[int] = Field(default_factory=EV)
    projektowanie_pcb: EvidenceValue[int] = Field(default_factory=EV)


class Kat4(BaseModel):
    dyspozycyjnosc_delegacje_proc: EvidenceValue[int] = Field(default_factory=EV)
    praca_w_terenie_poligon: EvidenceValue[bool] = Field(default_factory=EV)
    posiadanie_paszportu: EvidenceValue[bool] = Field(default_factory=EV)
    preferowany_model_pracy: EvidenceValue[str] = Field(default_factory=EV)
    preferowana_umowa: EvidenceValue[str] = Field(default_factory=EV)
    wymiar_etatu_proc: EvidenceValue[int] = Field(default_factory=EV)
    dyzury_weekendowe: EvidenceValue[bool] = Field(default_factory=EV)
    elastyczne_godziny: EvidenceValue[bool] = Field(default_factory=EV)
    maksymalny_czas_dojazdu_min: EvidenceValue[int] = Field(default_factory=EV)


class Kat5(BaseModel):
    typ_mbti: EvidenceValue[str] = Field(default_factory=EV)
    otwartosc_na_doswiadczenia: EvidenceValue[int] = Field(default_factory=EV)
    sumiennosc: EvidenceValue[int] = Field(default_factory=EV)
    odpornosc_na_stres: EvidenceValue[int] = Field(default_factory=EV)
    samodzielnosc: EvidenceValue[int] = Field(default_factory=EV)
    praca_w_chaosie: EvidenceValue[int] = Field(default_factory=EV)
    komunikacja_techniczna: EvidenceValue[int] = Field(default_factory=EV)
    asertywnosc: EvidenceValue[int] = Field(default_factory=EV)
    predyspozycje_liderskie: EvidenceValue[int] = Field(default_factory=EV)


class Kat6(BaseModel):
    lek_wysokosci: EvidenceValue[bool] = Field(default_factory=EV)
    klaustrofobia: EvidenceValue[bool] = Field(default_factory=EV)
    nadwrazliwosc_na_halas: EvidenceValue[bool] = Field(default_factory=EV)
    wada_wzroku_brak_stereoskopii: EvidenceValue[bool] = Field(default_factory=EV)
    problemy_z_kregoslupem: EvidenceValue[bool] = Field(default_factory=EV)
    choroba_lokomocyjna: EvidenceValue[bool] = Field(default_factory=EV)
    zgoda_na_prace_w_nocy: EvidenceValue[bool] = Field(default_factory=EV)
    wazne_orzeczenie_medycyny_pracy: EvidenceValue[bool] = Field(default_factory=EV)
    praca_z_polami_em_wn: EvidenceValue[bool] = Field(default_factory=EV)


class Kat7(BaseModel):
    lata_doswiadczenia_ogolne: EvidenceValue[float] = Field(default_factory=EV)
    lata_doswiadczenia_automotive: EvidenceValue[float] = Field(default_factory=EV)
    wdrozone_systemy_liczba: EvidenceValue[int] = Field(default_factory=EV)
    publikacje_lub_patenty: EvidenceValue[int] = Field(default_factory=EV)
    aktywny_github_open_source: EvidenceValue[bool] = Field(default_factory=EV)
    wystapienia_szkolenia: EvidenceValue[bool] = Field(default_factory=EV)
    integracja_hw_sw: EvidenceValue[int] = Field(default_factory=EV)
    praca_cleanroom_atex: EvidenceValue[bool] = Field(default_factory=EV)
    udzial_w_projektach_br: EvidenceValue[bool] = Field(default_factory=EV)


class Opinia(BaseModel):
    kind: OpinionKind
    sentiment_score: float = Field(default=0.0, ge=-1.0, le=1.0)
    claims: List[str] = Field(default_factory=list)
    contradictions_vs_cv: List[str] = Field(default_factory=list)
    evidence: str = ""
    confidence: float = Field(default=0.5, ge=0.0, le=1.0)


class Flaga(BaseModel):
    cecha: str
    opis: str
    cv_value: Optional[Any] = None
    opinion_claim: Optional[str] = None
    severity: float = 0.5


class Profil(BaseModel):
    id_kandydata: str
    aplikowana_rola: RolaProjektowa
    realny_profil_zawodowy: Optional[str] = None
    kat1: Kat1
    kat2: Kat2 = Field(default_factory=Kat2)
    kat3: Kat3 = Field(default_factory=Kat3)
    kat4: Kat4 = Field(default_factory=Kat4)
    kat5: Kat5 = Field(default_factory=Kat5)
    kat6: Kat6 = Field(default_factory=Kat6)
    kat7: Kat7 = Field(default_factory=Kat7)
    opinie: List[Opinia] = Field(default_factory=list)
    flagi: List[Flaga] = Field(default_factory=list)
    raw_tech_mentions: List[str] = Field(default_factory=list)
    meta: dict = Field(default_factory=dict)

    @model_validator(mode="after")
    def _zakresy(self):
        o = self.kat7.lata_doswiadczenia_ogolne.value
        a = self.kat7.lata_doswiadczenia_automotive.value
        if o is not None and not (0 <= o <= 50):
            raise ValueError("staz ogolny poza 0-50")
        if a is not None and not (0 <= a <= 50):
            raise ValueError("staz automotive poza 0-50")
        if o is not None and a is not None and a > o:
            raise ValueError("automotive nie moze przekraczac stazu ogolnego")
        for name in (
            "znajomosc_cpp", "znajomosc_python", "algorytmy_slam",
            "framework_ros2", "symulacja_gazebo_isaac", "systemy_rtos_linux",
            "cad_solidworks", "magistrale_can_ethernet", "projektowanie_pcb",
        ):
            ev = getattr(self.kat3, name)
            if ev.value is not None and not (1 <= int(ev.value) <= 5):
                raise ValueError(f"{name} poza 1-5")
        return self


def walk_cechy(obj: Any, prefix: str = "") -> list[tuple[str, EvidenceValue]]:
    """Lista (sciezka, EvidenceValue) z calego profilu."""
    out = []
    if isinstance(obj, EvidenceValue):
        return [(prefix, obj)]
    if isinstance(obj, BaseModel):
        for k, v in obj.__dict__.items():
            if k.startswith("_"):
                continue
            path = f"{prefix}.{k}" if prefix else k
            out.extend(walk_cechy(v, path))
    return out
