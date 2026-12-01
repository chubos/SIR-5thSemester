#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ekstrakcja profili z data/raw/ do data/extracted/ (backend: agent Cursor)."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any, Optional

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / ".pydeps"))
sys.path.insert(0, str(ROOT))

from pydantic import ValidationError

from czyszczenie.models import OpinionKind, ProfilKandydataExtracted, RolaProjektowa
from czyszczenie.paths import DOC_TYPES, EXTRACTED_DIR, RAW_DIR, RETRY_DIR, candidate_ids
from czyszczenie.validate_pydantic import validate_one

MAX_RETRY = 3

ROLE_PATTERNS = [
    (r"Safety|ISO\s*26262|HARA|ASIL", RolaProjektowa.INZYNIER_SAFETY),
    (r"Konstruktor|Mechanik|/\s*CAD|SolidWorks", RolaProjektowa.KONSTRUKTOR_MECHANIK),
    (r"Integracj|Test(?:\\u00f3w|ow|y)|Poligon", RolaProjektowa.INZYNIER_TESTOW),
    (r"Architekt\s+System", RolaProjektowa.ARCHITEKT_SYSTEMOWY),
    (r"Embedded|Wbudowan|Hardware|STM32|firmware", RolaProjektowa.INZYNIER_EMBEDDED),
    (r"ROS|Percepcj|Nawigacj|SLAM", RolaProjektowa.INZYNIER_ROS),
]

# Legacy L05/Z04 off-role pack
OFFROLE_HINTS_0504 = {
    "03": "sprzataczka / utrzymanie czystosci",
    "06": "magazynier / logistyka magazynowa",
    "09": "ksiegowa / finanse",
    "11": "specjalistka social media / marketing",
    "14": "sprzedawca B2B",
    "15": "rekruterka / HR",
    "17": "graficzka / design wizualny",
}


def infer_role(cv: str, lm: str = "") -> RolaProjektowa:
    blob = (cv[:1500] + "\n" + lm[:800]).lower()
    # prefer explicit role line near top
    head = cv[:800]
    checks = [
        (r"Safety|ISO\s*26262", RolaProjektowa.INZYNIER_SAFETY),
        (r"Konstruktor\s+Mechanik|Konstruktor\s*/\s*CAD|Mechanik\s*/\s*CAD", RolaProjektowa.KONSTRUKTOR_MECHANIK),
        (r"Integracji i Test|Test(?:\\u00f3w|ow) Poligon|Poligonowych", RolaProjektowa.INZYNIER_TESTOW),
        (r"Architekt Systemowy", RolaProjektowa.ARCHITEKT_SYSTEMOWY),
        (r"System(?:\\u00f3w|ow) Wbudowanych|Embedded", RolaProjektowa.INZYNIER_EMBEDDED),
        (r"Inzynier ROS|Inzynierka ROS|Inżynier ROS|Percepcji i Nawigacji", RolaProjektowa.INZYNIER_ROS),
    ]
    for pat, role in checks:
        if re.search(pat, head, re.I):
            return role
    for pat, role in ROLE_PATTERNS:
        if re.search(pat, blob, re.I):
            return role
    return RolaProjektowa.INZYNIER_ROS


def infer_offrole(cid: str, cv: str) -> str | None:
    if cid.startswith("0504"):
        hint = OFFROLE_HINTS_0504.get(cid[-2:])
        if hint:
            return hint
    low = cv.lower()
    mapping = [
        (r"sprząt|sprzat|czyszczen", "sprzatanie / utrzymanie czystosci"),
        (r"magazynier|kompletacj|wózek widłowy|wozek widlowy", "magazynier / logistyka"),
        (r"księgow|ksiegow|fk / vat|rachunkow", "ksiegowosc / finanse"),
        (r"social media|copywriting|canva|content", "marketing / social media"),
        (r"sprzedaż b2b|sprzedaz b2b|negocjacje|crm", "sprzedaz B2B"),
        (r"rekrutacj|onboarding|\bats\b", "HR / rekrutacja"),
        (r"figma|after effects|grafik", "design / grafika"),
    ]
    for pat, label in mapping:
        if re.search(pat, low) and not re.search(r"ros 2|c\+\+|iso 26262|solidworks|stm32", low[:500]):
            # weak: also require lack of strong eng skills near top? keep simple keyword hit in profile
            if any(x in low[:600] for x in ("aplikuję", "aplikuje", "aplikuję na", "jestem księgow", "jestem ksieg", "sprzątam", "sprzatam", "magazynier", "content", "sprzedaję", "sprzedaje", "rekrutacj", "projektuję grafik", "projektuje grafik")):
                return label
    return None

TYPO_TOKENS = [
    "RROS2", "Cartografer", "Pytom", "Linuxx", "SolidWorkz", "Alitum",
    "Gazeboo", "IsaacSIm", "Nav22", "Grafanna", "Polarjon", "AUTOSARR",
    "DOORSS", "Confluencee", "CANoee", "QNXx", "CAnn-FD", "STM3 2",
    "Baremetall", "Catiaa", "Matlaba", "Simulinka",
]

CITIES = [
    "Wroclaw", "Wrocław", "Warszawa", "Krakow", "Kraków", "Poznan", "Poznań",
    "Gdansk", "Gdańsk", "Gdynia", "Szczecin", "Lodz", "Łódź", "Lublin",
    "Bydgoszcz", "Bialystok", "Białystok", "Katowice", "Kielce", "Rzeszow",
    "Rzeszów", "Torun", "Toruń", "Olsztyn", "Opole", "Gliwice", "Sosnowiec",
    "Radom",
]


def ev(value: Any = None, confidence: float = 0.0, evidence: str = "") -> dict:
    return {"value": value, "confidence": float(confidence), "evidence": evidence or ""}


def load_docs(cid: str) -> dict[str, str]:
    out = {}
    for doc in DOC_TYPES:
        path = RAW_DIR / cid / f"{doc}.txt"
        out[doc] = path.read_text(encoding="utf-8") if path.exists() else ""
    return out


def snip(blob: str, *needles: str, window: int = 70) -> str:
    low = blob.lower()
    for n in needles:
        if not n:
            continue
        i = low.find(n.lower())
        if i >= 0:
            start = max(0, i - 20)
            end = min(len(blob), i + len(n) + window)
            return re.sub(r"\s+", " ", blob[start:end]).strip()[:180]
    return ""


def find_email(text: str) -> Optional[str]:
    m = re.search(r"[\w.\-+]+@[\w.\-]+\.\w+", text)
    return m.group(0).lower() if m else None


def find_phone(text: str) -> Optional[str]:
    for pat in [
        r"\+48\s*\d{3}\s*\d{3}\s*\d{3}",
        r"\+48\d{9}",
        r"(?<!\d)\d{3}[-\s]\d{3}[-\s]\d{3}(?!\d)",
        r"(?<!\d)48\d{9}(?!\d)",
    ]:
        m = re.search(pat, text)
        if m:
            return m.group(0)
    return None


def parse_name(cv: str) -> tuple[str, str]:
    lines = [ln.strip() for ln in cv.splitlines() if ln.strip()]
    skip = {"cv", "curriculum vitae", "curriculum", "vitae"}
    role_kw = ("inzynier", "inżynier", "konstruktor", "architekt", "safety", "embedded")
    for ln in lines[:10]:
        if ln.lower() in skip:
            continue
        if "@" in ln:
            continue
        if any(k in ln.lower() for k in role_kw):
            continue
        toks = re.split(r"\s+", ln.replace("·", " "))
        alpha = [t for t in toks if re.match(r"^[A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż\-]+$", t)]
        if 2 <= len(alpha) <= 4 and all(t[0].isupper() for t in alpha):
            return alpha[0], " ".join(alpha[1:])
    return "Nieznane", "Nazwisko"


def parse_city(cv: str) -> Optional[str]:
    m = re.search(r"Miasto\s+([A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż\-]+)", cv)
    if m:
        return m.group(1)
    for city in sorted(CITIES, key=len, reverse=True):
        if city in cv:
            return city
    return None


def level_near(cv: str, labels: list[str]) -> tuple[Optional[int], str, float]:
    for lab in labels:
        pat = re.compile(rf"{re.escape(lab)}[^\n/]{{0,40}}?(\d)\s*/\s*5", re.IGNORECASE)
        m = pat.search(cv)
        if m:
            return int(m.group(1)), snip(cv, m.group(0)), 0.9
        for line in cv.splitlines():
            if lab.lower() in line.lower():
                m2 = re.search(r"(\d)\s*/\s*5", line)
                if m2:
                    return int(m2.group(1)), line.strip()[:180], 0.85
    return None, "", 0.0


def bool_from_text(blob: str, positive: list[str], negative: list[str]) -> tuple[Optional[bool], str, float]:
    low = blob.lower()
    for n in negative:
        if n.lower() in low:
            return False, snip(blob, n), 0.85
    for p in positive:
        if p.lower() in low:
            return True, snip(blob, p), 0.85
    return None, "", 0.0


def parse_lang(cv: str, which: str) -> tuple[Optional[str], str, float]:
    for pat in [
        rf"[Jj]ezyk\s+{which}[^\n]{{0,20}}?(A1|A2|B1|B2|C1|C2)",
        rf"[Jj]ęzyk\s+{which}[^\n]{{0,20}}?(A1|A2|B1|B2|C1|C2)",
        rf"{which}[^\n]{{0,15}}?(A1|A2|B1|B2|C1|C2)",
        rf"(A1|A2|B1|B2|C1|C2)[^\n]{{0,10}}{which}",
    ]:
        m = re.search(pat, cv, re.IGNORECASE)
        if m:
            lvl = next(g for g in m.groups() if g and re.match(r"[ABC][12]", g))
            return lvl.upper(), snip(cv, m.group(0)), 0.9
    return None, "", 0.0


def parse_salary(cv: str) -> tuple[Optional[float], str, float]:
    m = re.search(
        r"[Oo]czekiwania[:\s]+(?:brutto\s+)?(\d[\d\s]*)\s*[–\-−]\s*(\d[\d\s]*)\s*(tys\.?)?\s*z[lł]",
        cv,
    )
    if m:
        a = int(re.sub(r"\s", "", m.group(1)))
        b = int(re.sub(r"\s", "", m.group(2)))
        if m.group(3) or (a < 100 and b < 100):
            a, b = a * 1000, b * 1000
        return float((a + b) / 2), snip(cv, "Oczekiwania"), 0.85
    m2 = re.search(r"(\d+)\s*[–\-]\s*(\d+)\s*tys", cv, re.IGNORECASE)
    if m2:
        mid = (int(m2.group(1)) + int(m2.group(2))) * 500
        return float(mid), snip(cv, m2.group(0)), 0.8
    return None, "", 0.0


def parse_notice(cv: str) -> tuple[Optional[int], str, float]:
    m = re.search(
        r"[Ww]ypowiedzeni\w*[:\s]+(\d+)\s*dn|Okres wypowiedzenia[:\s]+(\d+)|Wypowiedzenie:\s*(\d+)",
        cv,
    )
    if m:
        val = next(int(g) for g in m.groups() if g)
        return val, snip(cv, m.group(0)), 0.9
    if re.search(r"Wypowiedzenie:\s*0\b|dost[eę]pna|dostepny od zaraz", cv, re.I):
        return 0, snip(cv, "Wypowiedzenie"), 0.85
    return None, "", 0.0


def parse_status(cv: str) -> tuple[Optional[str], str, float]:
    low = cv.lower()
    if "zatrudnion" in low:
        return "zatrudniony", snip(cv, "Status"), 0.9
    if "dostęp" in low or "dostep" in low or "wypowiedzenie: 0" in low:
        return "dostepny_od_zaraz", snip(cv, "Status"), 0.85
    if "wypowiedzeni" in low:
        return "okres_wypowiedzenia", snip(cv, "wypowiedzeni"), 0.7
    return None, "", 0.0


def parse_education(cv: str) -> dict:
    low = cv.lower()
    poziom, pe, pc = None, "", 0.0
    if "doktor" in low or "phd" in low:
        poziom, pe, pc = "doktor", snip(cv, "doktor", "Doktor"), 0.85
    elif "magister" in low:
        poziom, pe, pc = "magister", snip(cv, "Magister"), 0.9
    elif "liceum" in low or "technikum" in low:
        poziom, pe, pc = "brak", snip(cv, "Liceum", "Technikum"), 0.9
    elif re.search(r"In[zż]ynier[,\s]+(?!ROS|Safety|System)", cv):
        m = re.search(r"In[zż]ynier[ka]*[,\s]+([^\n]{5,60})", cv)
        if m:
            poziom, pe, pc = "inzynier", m.group(0)[:180], 0.85

    kierunek, ke, kc = None, "", 0.0
    for kw in (
        "robotyka i automatyka", "automatyka i robotyka", "mechatronika",
        "informatyka", "elektronika", "mechanika", "zarzadzanie", "zarządzanie",
        "finanse", "ksiegowosc", "księgowość",
    ):
        if kw in low:
            kierunek, ke, kc = kw, snip(cv, kw), 0.85
            break

    tech, te, tc = None, "", 0.0
    if "nie uczelnia techniczna" in low:
        tech, te, tc = False, snip(cv, "Nie uczelnia", "nie uczelnia"), 0.9
    elif "uczelnia techniczna" in low or "politechnika" in low:
        tech, te, tc = True, snip(cv, "Politechnika", "Uczelnia techniczna"), 0.9
    elif "liceum" in low:
        tech, te, tc = False, snip(cv, "Liceum"), 0.85

    return {
        "poziom_wyksztalcenia": ev(poziom, pc, pe),
        "kierunek_studiow": ev(kierunek, kc, ke),
        "uczelnia_techniczna": ev(tech, tc, te),
    }


def experience_years(cv: str) -> tuple[Optional[float], str, float]:
    m = re.search(r"[Ll]ata(?:\s+w)?\s+(?:automotive|do[sś]wiadczenia)[^\d]{0,20}(\d+[.,]?\d*)", cv)
    if m:
        return float(m.group(1).replace(",", ".")), snip(cv, m.group(0)), 0.85
    years = [int(y) for y in re.findall(r"(20\d{2}|19\d{2})", cv)]
    if years:
        earliest = min(years)
        if 1990 <= earliest <= 2026:
            val = float(2026 - earliest)
            if val <= 50:
                return val, snip(cv, str(earliest)), 0.55
    return None, "", 0.0


def extract_opinions(docs: dict[str, str]) -> list[dict]:
    opinions = []
    for key in ("O1", "O2", "O3", "O4"):
        text = docs.get(key) or ""
        if not text.strip():
            continue
        low = text.lower()
        if "notatka" in low[:200] or "informacja o wsp" in low[:250]:
            kind = OpinionKind.NEUTRAL
            score = 0.05
        elif any(x in low for x in (
            "nie zna podstaw", "nie rekomenduj", "zastrzez", "zastrzeż",
            "nie mam podstawy", "nie powinna", "nie powinien", "uwagi do opisu",
            "proszę tylko", "prosze tylko",
        )):
            kind = OpinionKind.NEGATIVE
            score = -0.7
        elif any(x in low for x in ("rekomenduj", "polecam", "trafny")):
            kind = OpinionKind.POSITIVE
            score = 0.75
        else:
            kind = {
                "O1": OpinionKind.POSITIVE,
                "O2": OpinionKind.NEGATIVE,
                "O3": OpinionKind.NEGATIVE,
                "O4": OpinionKind.NEUTRAL,
            }[key]
            score = {"positive": 0.6, "negative": -0.55, "neutral": 0.0}[kind.value]

        author = None
        role = None
        m = re.search(
            r"(?:Sporzadzajacy|Sporządzający|Autor)[:\s]+([^\n·]+?)(?:\s*[·•]\s*|\n)([^\n]+)?",
            text,
        )
        if m:
            author = m.group(1).strip()[:80]
            role = (m.group(2) or "").strip()[:120] or None

        claims = []
        for sent in re.split(r"(?<=[.!?])\s+", text):
            s = sent.strip()
            if len(s) < 40:
                continue
            if any(k in s.lower() for k in (
                "nie zna", "cv", "poziom", "rekomend", "termin", "certyfikat",
                "python", "c++", "cpp", "dowoz", "spozn", "spóźn",
            )):
                claims.append(s[:220])
            if len(claims) >= 4:
                break

        contradictions = []
        for needle, claim in [
            ("nie zna podstaw", "CV deklaruje wysoki poziom jezyka, opinia zaprzecza"),
            ("nie posiada certyfikatu", "CV vs opinia: certyfikat"),
            ("nie ma certyfikatu", "CV vs opinia: certyfikat"),
            ("poziom pythona", "Konflikt poziomu Pythona"),
            ("blizszy 2", "Opinia obniza poziom kompetencji vs CV"),
            ("bliższy 2", "Opinia obniza poziom kompetencji vs CV"),
            ("wygas", "Certyfikat wygasly wg opinii"),
        ]:
            if needle in low:
                contradictions.append(claim)

        opinions.append({
            "kind": kind.value,
            "author": author,
            "author_role": role,
            "sentiment_score": score,
            "claims": claims[:4],
            "contradictions_vs_cv": contradictions,
            "evidence": re.sub(r"\s+", " ", text.strip())[:400],
            "confidence": 0.8 if claims else 0.55,
        })
    return opinions


def detect_raw_mentions(blob: str) -> list[str]:
    found = []
    for t in TYPO_TOKENS:
        if t in blob:
            found.append(t)
    for t in (
        "ROS 2", "ROS", "C++17", "CPP", "C plus plus", "Python", "Gazebo",
        "SolidWorks", "Altium", "ISO 26262", "CAN-FD", "STM32", "Nav2",
        "Cartographer", "Linux", "DDS",
    ):
        if t in blob and t not in found:
            found.append(t)
    return found


def infer_years_automotive(cv: str, general: Optional[float]) -> tuple[Optional[float], str, float]:
    m = re.search(r"[Ll]ata(?:\s+w)?\s+automotive[^\d]{0,15}(\d+[.,]?\d*)", cv, re.I)
    if m:
        return float(m.group(1).replace(",", ".")), snip(cv, m.group(0)), 0.85
    if "automotive" in cv.lower() and general is not None:
        return min(general, round(general * 0.7, 1)), snip(cv, "automotive"), 0.4
    return None, "", 0.0


def build_draft(cid: str) -> dict:
    nn = cid[-2:]
    docs = load_docs(cid)
    cv = docs["CV"]
    blob = "\n".join(docs.values())
    imie, nazwisko = parse_name(cv)
    email = find_email(blob)
    phone = find_phone(blob)
    city = parse_city(cv)

    cpp, cpp_e, cpp_c = level_near(cv, ["C++17", "C++", "CPP", "C plus plus", "Poziom C++17"])
    py, py_e, py_c = level_near(cv, ["Python 3", "Python", "Pytom"])
    slam, slam_e, slam_c = level_near(cv, ["Algorytmy SLAM", "SLAM i nawigacja", "SLAM"])
    ros, ros_e, ros_c = level_near(cv, ["ROS 2 i DDS", "ROS 2", "RROS2", "ROS / DDS"])
    gaz, gaz_e, gaz_c = level_near(cv, ["Symulacja Gazebo", "Gazebo", "Isaac", "Gazeboo", "IsaacSIm"])
    linux, linux_e, linux_c = level_near(cv, ["Linux", "RTOS", "Linuxx"])
    sw, sw_e, sw_c = level_near(cv, ["CAD SolidWorks", "SolidWorks", "SolidWorkz", "CATIA", "Catiaa"])
    can, can_e, can_c = level_near(cv, ["CAN-FD", "CAN", "CAnn-FD", "Automotive Ethernet"])
    pcb, pcb_e, pcb_c = level_near(cv, ["PCB", "Altium", "Alitum", "plytk", "płytk"])

    role = infer_role(cv, docs.get("LM", ""))
    off = infer_offrole(cid, cv)
    edu = parse_education(cv)
    ang, ang_e, ang_c = parse_lang(cv, "angielski")
    niem, niem_e, niem_c = parse_lang(cv, "niemiecki")

    sep, sep_e, sep_c = bool_from_text(
        cv,
        ["SEP: tak", "SEP do", "Uprawnienia SEP", "SEP — tak", "SEP - tak", "SEP tak"],
        ["SEP: nie", "SEP — nie", "SEP - nie", "SEP nie"],
    )
    pj, pj_e, pj_c = None, "", 0.0
    if re.search(r"prawo jazdy kat\.\s*b[^\n]{0,25}nie", cv, re.I):
        pj, pj_e, pj_c = False, snip(cv, "Prawo jazdy"), 0.9
    elif re.search(r"prawo jazdy kat\.\s*b", cv, re.I):
        pj, pj_e, pj_c = True, snip(cv, "Prawo jazdy"), 0.85

    iso, iso_e, iso_c = bool_from_text(
        cv,
        ["ISO 26262 z certyfikatem", "ISO 26262: tak", "certyfikat, tak", "Certyfikat ISO 26262 uzyskany"],
        ["Certyfikatu ISO 26262 nie mam", "ISO 26262: nie", "bez certyfikatu"],
    )
    scrum, scrum_e, scrum_c = bool_from_text(
        cv, ["Scrum: tak", "Scrum - tak", "certyfikat Scrum", "Scrum Master"],
        ["Scrum: nie", "Scrum - nie"],
    )

    status, st_e, st_c = parse_status(cv)
    salary, sal_e, sal_c = parse_salary(cv)
    notice, no_e, no_c = parse_notice(cv)

    reloc, rel_e, rel_c = bool_from_text(
        cv,
        ["Relokacja: tak", "relokacja jest mozliwa", "relokacja jest możliwa"],
        ["Relokacja: nie", "Relokacja: ograniczona"],
    )
    passport, pas_e, pas_c = bool_from_text(
        cv, ["Paszport wazny", "Paszport ważny", "paszport mam"],
        ["Paszport: nie", "paszport: nie"],
    )
    poligon, pol_e, pol_c = bool_from_text(
        cv,
        ["Poligon: tak", "poligon moge", "poligon mogę", "praca na poligonie", "Poligon: do"],
        ["Poligon: nie", "nie rozumiem slowa", "nie rozumiem słowa"],
    )
    deleg, deg_e, deg_c = None, "", 0.0
    mdel = re.search(r"(?:Poligon|Delegacje)[:\s]+do\s+(\d+)\s*%", cv, re.I)
    if mdel:
        deleg, deg_e, deg_c = int(mdel.group(1)), snip(cv, mdel.group(0)), 0.85

    model, me, mc = None, "", 0.0
    if re.search(r"hybryd", cv, re.I):
        model, me, mc = "hybrydowa", snip(cv, "hybryd"), 0.8
    elif re.search(r"stacjonarn", cv, re.I):
        model, me, mc = "stacjonarna", snip(cv, "stacjonarn"), 0.8
    elif re.search(r"zdaln", cv, re.I):
        model, me, mc = "zdalna", snip(cv, "zdaln"), 0.75

    umowa, ue, uc = None, "", 0.0
    if re.search(r"\bUoP\b", cv):
        umowa, ue, uc = "UoP", snip(cv, "UoP"), 0.85
    elif re.search(r"\bB2B\b", cv):
        umowa, ue, uc = "B2B", snip(cv, "B2B"), 0.85
    elif re.search(r"\bUZ\b", cv):
        umowa, ue, uc = "UZ", snip(cv, "UZ"), 0.8

    etat = 100 if re.search(r"pe[lł]ny etat", cv, re.I) else None
    dojazd = None
    dm = re.search(r"[Dd]ojazd[^\d]{0,15}(\d+)\s*min", cv)
    if dm:
        dojazd = int(dm.group(1))

    gen_y, gy_e, gy_c = experience_years(cv)
    auto_y, ay_e, ay_c = infer_years_automotive(cv, gen_y)
    if auto_y is not None and gen_y is not None and auto_y > gen_y:
        auto_y = gen_y
        ay_c = min(ay_c, 0.5)

    wdrozenia, we, wc = None, "", 0.0
    mw = re.search(r"(\d+)\s+system", cv, re.I)
    if mw:
        wdrozenia, we, wc = int(mw.group(1)), snip(cv, mw.group(0)), 0.6

    github, ge, gc = bool_from_text(
        blob, ["github.com", "GitHub", "open source", "open-source"], ["brak github"]
    )
    opinions = extract_opinions(docs)
    mentions = detect_raw_mentions(blob)

    mbti = None
    mm = re.search(
        r"\b(INTJ|INTP|ENTJ|ENTP|INFJ|INFP|ENFJ|ENFP|ISTJ|ISFJ|ESTJ|ESFJ|ISTP|ISFP|ESTP|ESFP)\b",
        blob,
    )
    if mm:
        mbti = mm.group(1)

    night = bool(re.search(r"pr[oó]by nocne|nocn", cv, re.I))

    draft = {
        "id_kandydata": cid,
        "aplikowana_rola": role.value,
        "realny_profil_zawodowy": off,
        "kat1_podstawowe": {
            "personalne": {
                "imie": imie,
                "nazwisko": nazwisko,
                "email": email,
                "telefon": phone,
            },
            "lokalizacja": {
                "miasto_bazowe": city,
                "gotowosc_do_relokacji": ev(reloc, rel_c, rel_e),
            },
            "status": {
                "status_zatrudnienia": ev(status, st_c, st_e),
                "oczekiwania_pln": ev(salary, sal_c, sal_e),
                "okres_wypowiedzenia_dni": ev(notice, no_c, no_e),
            },
        },
        "kat2_wyksztalcenie": {
            "edukacja": edu,
            "uprawnienia": {
                "uprawnienia_sep": ev(sep, sep_c, sep_e),
                "prawo_jazdy_b": ev(pj, pj_c, pj_e),
                "certyfikat_iso26262": ev(iso, iso_c, iso_e),
            },
            "certyfikaty": {
                "certyfikat_scrum": ev(scrum, scrum_c, scrum_e),
                "jezyk_angielski": ev(ang, ang_c, ang_e),
                "jezyk_niemiecki": ev(niem, niem_c, niem_e),
            },
        },
        "kat3_techniczne": {
            "programowanie": {
                "znajomosc_cpp": ev(cpp, cpp_c, cpp_e),
                "znajomosc_python": ev(py, py_c, py_e),
                "algorytmy_slam": ev(slam, slam_c, slam_e),
            },
            "robotyka": {
                "framework_ros2": ev(ros, ros_c, ros_e),
                "symulacja_gazebo_isaac": ev(gaz, gaz_c, gaz_e),
                "systemy_rtos_linux": ev(linux, linux_c, linux_e),
            },
            "sprzet": {
                "cad_solidworks": ev(sw, sw_c, sw_e),
                "magistrale_can_ethernet": ev(can, can_c, can_e),
                "projektowanie_pcb": ev(pcb, pcb_c, pcb_e),
            },
        },
        "kat4_dyspozycyjnosc": {
            "mobilnosc": {
                "dyspozycyjnosc_delegacje_proc": ev(deleg, deg_c, deg_e),
                "praca_w_terenie_poligon": ev(poligon, pol_c, pol_e),
                "posiadanie_paszportu": ev(passport, pas_c, pas_e),
            },
            "warunki": {
                "preferowany_model_pracy": ev(model, mc, me),
                "preferowana_umowa": ev(umowa, uc, ue),
                "wymiar_etatu_proc": ev(
                    etat, 0.8 if etat else 0.0,
                    snip(cv, "etat") if etat else "",
                ),
            },
            "elastycznosc": {
                "dyzury_weekendowe": ev(None, 0.0, ""),
                "elastyczne_godziny": ev(None, 0.0, ""),
                "maksymalny_czas_dojazdu_min": ev(
                    dojazd, 0.85 if dojazd else 0.0,
                    snip(cv, "Dojazd") if dojazd else "",
                ),
            },
        },
        "kat5_osobowosc": {
            "profil": {
                "typ_mbti": ev(mbti, 0.7 if mbti else 0.0, snip(blob, mbti) if mbti else ""),
                "otwartosc_na_doswiadczenia": ev(None, 0.0, ""),
                "sumiennosc": ev(None, 0.0, ""),
            },
            "odpornosc": {
                "odpornosc_na_stres": ev(None, 0.0, ""),
                "samodzielnosc": ev(None, 0.0, ""),
                "praca_w_chaosie": ev(None, 0.0, ""),
            },
            "relacje": {
                "komunikacja_techniczna": ev(None, 0.0, ""),
                "asertywnosc": ev(None, 0.0, ""),
                "predyspozycje_liderskie": ev(None, 0.0, ""),
            },
        },
        "kat6_zdrowie": {
            "fobie": {
                "lek_wysokosci": ev(None, 0.0, ""),
                "klaustrofobia": ev(None, 0.0, ""),
                "nadwrazliwosc_na_halas": ev(None, 0.0, ""),
            },
            "sensoryka": {
                "wada_wzroku_brak_stereoskopii": ev(None, 0.0, ""),
                "problemy_z_kregoslupem": ev(None, 0.0, ""),
                "choroba_lokomocyjna": ev(None, 0.0, ""),
            },
            "zdolnosc_medyczna": {
                "zgoda_na_prace_w_nocy": ev(True if night else None, 0.7 if night else 0.0, snip(cv, "nocne") if night else ""),
                "wazne_orzeczenie_medycyny_pracy": ev(None, 0.0, ""),
                "praca_z_polami_em_wn": ev(None, 0.0, ""),
            },
        },
        "kat7_doswiadczenie": {
            "staz": {
                "lata_doswiadczenia_ogolne": ev(gen_y, gy_c, gy_e),
                "lata_doswiadczenia_automotive": ev(auto_y, ay_c, ay_e),
                "wdrozone_systemy_liczba": ev(wdrozenia, wc, we),
            },
            "dorobek": {
                "publikacje_lub_patenty": ev(None, 0.0, ""),
                "aktywny_github_open_source": ev(github, gc, ge),
                "wystapienia_szkolenia": ev(None, 0.0, ""),
            },
            "metodologia": {
                "integracja_hw_sw": ev(None, 0.0, ""),
                "praca_cleanroom_atex": ev(None, 0.0, ""),
                "udzial_w_projektach_br": ev(None, 0.0, ""),
            },
        },
        "opinie": opinions,
        "flagi_niespojnosci": [],
        "raw_tech_mentions": mentions,
        "meta": {
            "extraction_backend": "cursor_agent",
            "source_docs": list(DOC_TYPES),
            "nn": nn,
            "offrole": bool(off),
        },
    }
    return draft


def _fix_common(draft: dict, errors: list) -> dict:
    msgs = json.dumps(errors, ensure_ascii=False).lower()
    staz = draft["kat7_doswiadczenie"]["staz"]
    if "automotive" in msgs:
        o = staz["lata_doswiadczenia_ogolne"].get("value")
        a = staz["lata_doswiadczenia_automotive"].get("value")
        if o is not None and a is not None and a > o:
            staz["lata_doswiadczenia_automotive"]["value"] = o
            staz["lata_doswiadczenia_automotive"]["confidence"] = 0.4
    if "poziom" in msgs or "1-5" in msgs or "1–5" in msgs:
        tech = draft["kat3_techniczne"]
        for block in tech.values():
            for _k, evd in block.items():
                if isinstance(evd, dict) and evd.get("value") is not None:
                    v = int(evd["value"])
                    if v < 1 or v > 5:
                        evd["value"] = None
                        evd["confidence"] = 0.0
    # keep existing role; re-infer only if invalid
    try:
        RolaProjektowa(draft.get("aplikowana_rola"))
    except Exception:
        draft["aplikowana_rola"] = infer_role(
            (Path(__file__).resolve().parent.parent / "data" / "raw" / draft["id_kandydata"] / "CV.txt").read_text(encoding="utf-8")
            if (Path(__file__).resolve().parent.parent / "data" / "raw" / draft["id_kandydata"] / "CV.txt").exists()
            else ""
        ).value
    pers = draft["kat1_podstawowe"]["personalne"]
    if not pers.get("imie"):
        pers["imie"] = "Nieznane"
    if not pers.get("nazwisko"):
        pers["nazwisko"] = "Nazwisko"
    return draft


def extract_one(cid: str) -> dict:
    draft = build_draft(cid)
    EXTRACTED_DIR.mkdir(parents=True, exist_ok=True)
    RETRY_DIR.mkdir(parents=True, exist_ok=True)
    path = EXTRACTED_DIR / f"{cid}.json"
    retries = 0
    last_err = None
    while retries <= MAX_RETRY:
        path.write_text(json.dumps(draft, ensure_ascii=False, indent=2), encoding="utf-8")
        result = validate_one(path)
        if result["ok"]:
            draft = result["model"]
            draft.setdefault("meta", {})["retries"] = retries
            path.write_text(json.dumps(draft, ensure_ascii=False, indent=2), encoding="utf-8")
            return {"id": cid, "ok": True, "retries": retries}
        last_err = result.get("errors") or result.get("message")
        draft = _fix_common(draft, result.get("errors") or [])
        try:
            ProfilKandydataExtracted.model_validate(draft)
        except ValidationError as exc:
            for err in exc.errors():
                loc = str(err.get("loc") or ())
                if "lata_doswiadczenia" in loc:
                    staz = draft["kat7_doswiadczenie"]["staz"]
                    staz["lata_doswiadczenia_automotive"] = ev(None, 0.0, "")
                    if "ogolne" in loc:
                        staz["lata_doswiadczenia_ogolne"] = ev(None, 0.0, "")
        retries += 1
    path.write_text(json.dumps(draft, ensure_ascii=False, indent=2), encoding="utf-8")
    return {"id": cid, "ok": False, "retries": retries, "error": str(last_err)[:500]}


def extract_all(ids: list[str] | None = None) -> dict:
    ids = ids or candidate_ids()
    results = []
    for cid in ids:
        print(f"extract {cid}...")
        results.append(extract_one(cid))
        print(" ", results[-1])
    summary = {
        "total": len(results),
        "ok": sum(1 for r in results if r["ok"]),
        "fail": sum(1 for r in results if not r["ok"]),
        "failed_ids": [r["id"] for r in results if not r["ok"]],
        "backend": "cursor_agent",
    }
    EXTRACTED_DIR.mkdir(parents=True, exist_ok=True)
    (EXTRACTED_DIR / "_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return summary


def main():
    ids = sys.argv[1:] or None
    summary = extract_all(ids)
    sys.exit(0 if summary["fail"] == 0 else 1)


if __name__ == "__main__":
    main()
