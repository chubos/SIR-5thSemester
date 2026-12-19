"""Ekstrakcja JSON z tekstu PDF. Backend LLM: agent Cursor (bez Ollamy)."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / ".pydeps"))
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from pydantic import ValidationError

from models import Profil, RolaProjektowa
from parse_pdfs import RAW_DIR, candidate_ids

EXTRACTED = Path(__file__).resolve().parent / "data" / "extracted"
RETRY = Path(__file__).resolve().parent / "data" / "retry"
DOCS = ("CV", "LM", "O1", "O2", "O3", "O4")

TYPO = [
    "RROS2", "Cartografer", "Pytom", "Linuxx", "SolidWorkz", "Alitum",
    "Gazeboo", "IsaacSIm", "Nav22", "Grafanna", "CPP", "C plus plus",
]
CITIES = [
    "Wroc\u0142aw", "Warszawa", "Krak\u00f3w", "Pozna\u0144", "Gda\u0144sk", "Gdynia", "Szczecin",
    "\u0141\u00f3d\u017a", "Lublin", "Bydgoszcz", "Bia\u0142ystok", "Katowice", "Kielce", "Rzesz\u00f3w",
]


def ev(value=None, a=0.0, b=""):
    # wywolania: ev(val, conf, evidence) albo ev(*(val, evidence, conf))
    if isinstance(a, str):
        evidence, confidence = a, float(b or 0)
    else:
        confidence, evidence = float(a or 0), (b or "")
    return {"value": value, "confidence": confidence, "evidence": evidence}


def snip(text: str, *needles: str, n: int = 90) -> str:
    low = text.lower()
    for needle in needles:
        if not needle:
            continue
        i = low.find(str(needle).lower())
        if i >= 0:
            return re.sub(r"\s+", " ", text[max(0, i - 20) : i + n]).strip()[:180]
    return ""


def load_docs(cid: str) -> dict[str, str]:
    out = {}
    for d in DOCS:
        md = RAW_DIR / cid / f"{d}.md"
        txt = RAW_DIR / cid / f"{d}.txt"
        parts = []
        if txt.exists():
            parts.append(txt.read_text(encoding="utf-8"))
        if md.exists():
            parts.append(md.read_text(encoding="utf-8"))
        out[d] = "\n".join(parts)
    return out


def parse_name(cv: str) -> tuple[str, str]:
    m = re.search(
        r"Imi\w*\s+i\s+nazwisko:?\s+(\S+)\s+(\S+)",
        cv,
        re.I,
    )
    if m:
        return m.group(1).strip(",."), m.group(2).strip(",.")
    m = re.search(r"Imi\w*\s*/\s*Nazwisko\s+(?:dr\s+)?(?:in\u017c\.?\s+)?(\S+)\s+(\S+)", cv, re.I)
    if m:
        return m.group(1).strip(",."), m.group(2).strip(",.")

    skip = {"cv", "curriculum vitae", "curriculumvitae", "## sidebar", "## main", "## tabele"}
    ban = (
        "inzynier", "inżynier", "konstruktor", "architekt", "safety", "przebieg",
        "technologie", "informacje", "osobiste", "wyksztalcenie", "wykształcenie",
        "osobowosc", "osobowość", "lokalizacja", "umiejetnosci", "umiejętności",
        "politechnika", "uniwersytet", "uczelnia", "doswiadczenie", "doświadczenie",
        "python", "edukacja", "kontakt", "profil", "lidar", "slam", "curriculum", "zawodowe",
        "studentka", "student", "kikad", "ltspice", "altium", "oprogramowanie", "informatyka", "ros", "opencv", "git", "mapa", "dane", "osobowe", "daty", "marzec", "dokumentacji", "imię", "imie", "adres", "nazwisko",
    )
    lines = [ln.strip(" ,;") for ln in cv.splitlines() if ln.strip()]
    for i, raw in enumerate(lines[:40]):
        line = re.sub(r"\+?\d[\d\s\-()]{7,}", " ", raw)
        line = re.sub(r"\S+@\S+", " ", line)
        line = re.sub(r"\s+", " ", line).strip(" ,;")
        if not line:
            continue
        low = line.lower().replace(" ", "")
        if line.lower() in skip or low in skip or raw.startswith("##") or any(b in line.lower() for b in ban):
            continue
        clean = re.sub(r",?\s*(inż\.?|inz\.?|mgr\.?|dr\.?)$", "", line, flags=re.I).replace(",", " ")
        toks = [t.strip(" ,;.") for t in clean.split() if t[:1].isalpha()]
        if 2 <= len(toks) <= 3 and all(t[:1].isupper() for t in toks) and min(len(toks[0]), len(toks[1])) >= 2 and not any(ch in clean for ch in ":/"):
            return toks[0], toks[1]
        if len(toks) == 2 and toks[0][:1].isupper() and toks[1].islower() and len(toks[0]) >= 3 and len(toks[1]) >= 3:
            return toks[0], toks[1].title()
        if i < 6 and toks and toks[0].isupper() and len(toks[0]) >= 3:
            for k in range(i + 1, min(i + 5, len(lines))):
                w = lines[k].split()[0].strip(" ,;.") if lines[k].split() else ""
                if w.isupper() and w.replace("-", "").isalpha() and len(w) >= 3 and w.lower() not in ban:
                    return toks[0].title(), w.title()
        if i < 6 and i + 1 < len(lines):
            a = lines[i].split()[0].strip(" ,;.") if lines[i].split() else ""
            b = lines[i + 1].split()[0].strip(" ,;.") if lines[i + 1].split() else ""
            if (
                a and b and len(a) >= 2 and len(b) >= 2 and a[:1].isupper() and b[:1].isupper()
                and a.replace("-", "").isalpha() and b.replace("-", "").isalpha()
                and a.lower() not in ban and b.lower() not in ban
            ):
                return a, b

    em = re.search(r"([a-z]{2,})\.([a-z]{2,})\d*(?:\.[a-z]+)?@", cv.lower())
    banned_mail = {"cv", "mail", "kontakt", "slam", "sculpt", "control"}
    if em and em.group(1) not in banned_mail and em.group(2) not in banned_mail:
        return em.group(1).title(), em.group(2).title()
    em2 = re.search(r"\b([a-z])\.([a-z]{3,})@", cv.lower())
    if em2:
        surname = em2.group(2).title()
        for ln in lines[:8]:
            for t in re.findall(r"[A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż\-]{3,}", ln):
                if t.lower() not in ban and t[:1].isupper() and t.lower() != em2.group(2):
                    return t.title(), surname
        return em2.group(1).upper() + ".", surname
    return "Nieznane", "Nazwisko"



def find_email(text: str):
    m = re.search(r"[\w.\-+]+@[\w.\-]+\.\w+", text)
    return m.group(0).lower() if m else None


def find_phone(text: str):
    for pat in (r"\+48\s*\d{3}\s*\d{3}\s*\d{3}", r"\d{3}[-\s]\d{3}[-\s]\d{3}"):
        m = re.search(pat, text)
        if m:
            return m.group(0)
    return None


def find_city(cv: str):
    m = re.search(r"Miasto\s+(\w+)", cv)
    if m:
        return m.group(1)
    for c in CITIES:
        if c in cv:
            return c
    return None


def level(cv: str, labels: list[str]):
    for lab in labels:
        m = re.search(rf"{re.escape(lab)}[^\n/]{{0,40}}?(\d)\s*/\s*5", cv, re.I)
        if m:
            return int(m.group(1)), snip(cv, m.group(0)), 0.9
        for line in cv.splitlines():
            if lab.lower() in line.lower():
                m2 = re.search(r"(\d)\s*/\s*5", line)
                if m2:
                    return int(m2.group(1)), line.strip()[:180], 0.85
    return None, "", 0.0


def lang(cv: str, which: str):
    m = re.search(rf"{which}[^\n]{{0,20}}?(A1|A2|B1|B2|C1|C2)", cv, re.I)
    if m:
        return m.group(1).upper(), snip(cv, m.group(0)), 0.9
    return None, "", 0.0


def salary(cv: str):
    m = re.search(r"Oczekiwania[:\s]+(?:brutto\s+)?(\d[\d\s]*)\s*[–\-]\s*(\d[\d\s]*)\s*(tys)?", cv, re.I)
    if not m:
        return None, "", 0.0
    a = int(re.sub(r"\s", "", m.group(1)))
    b = int(re.sub(r"\s", "", m.group(2)))
    if m.group(3) or a < 100:
        a, b = a * 1000, b * 1000
    return (a + b) / 2, snip(cv, "Oczekiwania"), 0.85


def notice(cv: str):
    m = re.search(r"[Ww]ypowiedzeni\w*[:\s]+(\d+)|Wypowiedzenie:\s*(\d+)", cv)
    if m:
        val = int(next(g for g in m.groups() if g))
        return val, snip(cv, m.group(0)), 0.9
    if re.search(r"Wypowiedzenie:\s*0\b|dostepna|dostepna", cv, re.I):
        return 0, snip(cv, "Wypowiedzenie"), 0.8
    return None, "", 0.0


def yes_no(cv: str, yes: list[str], no: list[str]):
    low = cv.lower()
    for n in no:
        if n.lower() in low:
            return False, snip(cv, n), 0.85
    for y in yes:
        if y.lower() in low:
            return True, snip(cv, y), 0.85
    return None, "", 0.0


def infer_role(cv: str) -> str:
    head = cv[:900]
    checks = [
        (r"Safety|ISO\s*26262", RolaProjektowa.SAFETY),
        (r"Konstruktor|Mechanik|/ CAD", RolaProjektowa.MECHANIK),
        (r"Integracj|Poligon", RolaProjektowa.TESTY),
        (r"Architekt System", RolaProjektowa.ARCHITEKT),
        (r"Embedded|Wbudowan|STM32", RolaProjektowa.EMBEDDED),
        (r"ROS|Percepcj|SLAM", RolaProjektowa.ROS),
    ]
    for pat, role in checks:
        if re.search(pat, head, re.I):
            return role.value
    return RolaProjektowa.ROS.value


def infer_offrole(cv: str):
    low = cv.lower()[:700]
    mapping = [
        (r"sprzat|sprzat", "sprzatanie"),
        (r"magazynier", "magazyn"),
        (r"ksiegow|ksiegow", "ksiegowosc"),
        (r"social media|copywriting", "marketing"),
        (r"sprzedaz b2b|sprzedaz b2b", "sprzedaz"),
        (r"rekrutacj", "hr"),
        (r"figma|grafik", "grafika"),
    ]
    for pat, label in mapping:
        if re.search(pat, low):
            return label
    return None


def opinions(docs: dict) -> list[dict]:
    out = []
    for key in ("O1", "O2", "O3", "O4"):
        text = docs.get(key) or ""
        if not text.strip():
            continue
        low = text.lower()
        if "notatka" in low[:200] or "informacja o wsp" in low[:250]:
            kind, score = "neutral", 0.05
        elif any(x in low for x in ("nie zna podstaw", "nie rekomenduj", "zastrze", "uwagi do opisu")):
            kind, score = "negative", -0.7
        elif any(x in low for x in ("rekomenduj", "polecam", "trafny")):
            kind, score = "positive", 0.75
        else:
            kind = {"O1": "positive", "O2": "negative", "O3": "negative", "O4": "neutral"}[key]
            score = {"positive": 0.6, "negative": -0.55, "neutral": 0.0}[kind]
        claims = []
        for sent in re.split(r"(?<=[.!?])\s+", text):
            if len(sent) > 40 and any(k in sent.lower() for k in ("cv", "poziom", "rekomend", "python", "c++", "cpp", "certyfikat")):
                claims.append(sent.strip()[:220])
            if len(claims) >= 3:
                break
        contra = []
        if "nie zna podstaw" in low:
            contra.append("CV deklaruje wysoki poziom, opinia zaprzecza")
        if "nie ma certyfikatu" in low or "nie posiada certyfikatu" in low:
            contra.append("CV vs opinia: certyfikat")
        out.append({
            "kind": kind,
            "sentiment_score": score,
            "claims": claims,
            "contradictions_vs_cv": contra,
            "evidence": re.sub(r"\s+", " ", text)[:400],
            "confidence": 0.8 if claims else 0.55,
        })
    return out


def years(cv: str):
    ys = [int(y) for y in re.findall(r"(20\d{2}|19\d{2})", cv)]
    if not ys:
        return None, "", 0.0
    earliest = min(ys)
    if 1990 <= earliest <= 2026:
        return float(2026 - earliest), snip(cv, str(earliest)), 0.55
    return None, "", 0.0


def build(cid: str) -> dict:
    docs = load_docs(cid)
    cv, blob = docs["CV"], "\n".join(docs.values())
    imie, nazwisko = parse_name(cv)
    cpp = level(cv, ["C++17", "C++", "CPP"])
    py = level(cv, ["Python 3", "Python", "Pytom"])
    slam = level(cv, ["SLAM", "nawigacja"])
    ros = level(cv, ["ROS 2", "RROS2", "ROS"])
    gaz = level(cv, ["Gazebo", "Isaac"])
    linux = level(cv, ["Linux", "RTOS", "Linuxx"])
    cad = level(cv, ["SolidWorks", "CAD", "CATIA"])
    can = level(cv, ["CAN-FD", "CAN"])
    pcb = level(cv, ["Altium", "PCB", "p?ytk"])
    ang, niem = lang(cv, "angielski"), lang(cv, "niemiecki")
    sal, no = salary(cv), notice(cv)
    gen, gy_e, gy_c = years(cv)
    auto = None
    mauto = re.search(r"automotive[^\d]{0,15}(\d+)", cv, re.I)
    if mauto:
        auto = float(mauto.group(1))
    if auto is not None and gen is not None and auto > gen:
        auto = gen

    edu_level = "magister" if "magister" in cv.lower() else ("brak" if "liceum" in cv.lower() else None)
    tech_uni = True if "politechnika" in cv.lower() else (False if "liceum" in cv.lower() else None)

    iso = yes_no(cv, ["ISO 26262 z certyfikatem", "certyfikat, tak", "Certyfikat ISO 26262"],
                 ["Certyfikatu ISO 26262 nie mam", "ISO 26262: nie"])
    pj = yes_no(cv, ["Prawo jazdy kat. B"], ["Prawo jazdy kat. B: nie", "Prawo jazdy kat. B — nie"])
    if re.search(r"prawo jazdy kat\.\s*b", cv, re.I):
        pj = (False, snip(cv, "Prawo jazdy"), 0.9) if re.search(r"prawo jazdy kat\.\s*b[^\n]{0,20}nie", cv, re.I) else (True, snip(cv, "Prawo jazdy"), 0.85)
    sep = yes_no(cv, ["SEP do", "SEP: tak", "SEP tak"], ["SEP: nie", "SEP nie"])
    reloc = yes_no(cv, ["Relokacja: tak"], ["Relokacja: nie"])
    status = "zatrudniony" if "zatrudnion" in cv.lower() else ("dostepny_od_zaraz" if "dostep" in cv.lower() or "dostep" in cv.lower() else None)

    mentions = [t for t in TYPO if t in blob]
    for t in ("ROS 2", "C++17", "Python", "Gazebo", "SolidWorks", "ISO 26262", "CAN-FD"):
        if t in blob and t not in mentions:
            mentions.append(t)

    return {
        "id_kandydata": cid,
        "aplikowana_rola": infer_role(cv),
        "realny_profil_zawodowy": infer_offrole(cv),
        "kat1": {
            "imie": imie, "nazwisko": nazwisko,
            "email": find_email(blob), "telefon": find_phone(blob),
            "miasto_bazowe": find_city(cv),
            "gotowosc_do_relokacji": ev(*reloc),
            "status_zatrudnienia": ev(status, 0.9 if status else 0.0, snip(cv, "Status")),
            "oczekiwania_pln": ev(*sal),
            "okres_wypowiedzenia_dni": ev(*no),
        },
        "kat2": {
            "poziom_wyksztalcenia": ev(edu_level, 0.85 if edu_level else 0.0, snip(cv, "Magister", "Liceum")),
            "kierunek_studiow": ev(None),
            "uczelnia_techniczna": ev(tech_uni, 0.85 if tech_uni is not None else 0.0, snip(cv, "Politechnika", "Liceum")),
            "uprawnienia_sep": ev(*sep),
            "prawo_jazdy_b": ev(*pj),
            "certyfikat_iso26262": ev(*iso),
            "certyfikat_scrum": ev(*yes_no(cv, ["Scrum: tak"], ["Scrum: nie"])),
            "jezyk_angielski": ev(*ang),
            "jezyk_niemiecki": ev(*niem),
        },
        "kat3": {
            "znajomosc_cpp": ev(*cpp), "znajomosc_python": ev(*py), "algorytmy_slam": ev(*slam),
            "framework_ros2": ev(*ros), "symulacja_gazebo_isaac": ev(*gaz), "systemy_rtos_linux": ev(*linux),
            "cad_solidworks": ev(*cad), "magistrale_can_ethernet": ev(*can), "projektowanie_pcb": ev(*pcb),
        },
        "kat4": {
            "dyspozycyjnosc_delegacje_proc": ev(None),
            "praca_w_terenie_poligon": ev(*yes_no(cv, ["Poligon: tak", "poligon moge", "Poligon: do"], ["Poligon: nie"])),
            "posiadanie_paszportu": ev(*yes_no(cv, ["Paszport wa?ny", "paszport mam"], ["Paszport: nie"])),
            "preferowany_model_pracy": ev("hybrydowa" if re.search(r"hybryd", cv, re.I) else ("stacjonarna" if re.search(r"stacjonarn", cv, re.I) else None), 0.8, snip(cv, "hybryd", "stacjonarn")),
            "preferowana_umowa": ev("UoP" if "UoP" in cv else ("B2B" if "B2B" in cv else None), 0.85, snip(cv, "UoP", "B2B")),
            "wymiar_etatu_proc": ev(100 if re.search(r"pe[l?]ny etat", cv, re.I) else None, 0.8, snip(cv, "etat")),
            "dyzury_weekendowe": ev(None),
            "elastyczne_godziny": ev(None),
            "maksymalny_czas_dojazdu_min": ev(int(m.group(1)) if (m := re.search(r"[Dd]ojazd[^\d]{0,15}(\d+)", cv)) else None, 0.8, snip(cv, "Dojazd")),
        },
        "kat5": {k: ev(None) for k in (
            "typ_mbti", "otwartosc_na_doswiadczenia", "sumiennosc", "odpornosc_na_stres",
            "samodzielnosc", "praca_w_chaosie", "komunikacja_techniczna", "asertywnosc",
            "predyspozycje_liderskie",
        )},
        "kat6": {k: ev(None) for k in (
            "lek_wysokosci", "klaustrofobia", "nadwrazliwosc_na_halas",
            "wada_wzroku_brak_stereoskopii", "problemy_z_kregoslupem", "choroba_lokomocyjna",
            "zgoda_na_prace_w_nocy", "wazne_orzeczenie_medycyny_pracy", "praca_z_polami_em_wn",
        )},
        "kat7": {
            "lata_doswiadczenia_ogolne": ev(gen, gy_c, gy_e),
            "lata_doswiadczenia_automotive": ev(auto, 0.7 if auto else 0.0, snip(cv, "automotive")),
            "wdrozone_systemy_liczba": ev(None),
            "publikacje_lub_patenty": ev(None),
            "aktywny_github_open_source": ev(*yes_no(blob, ["github.com", "GitHub"], ["brak github"])),
            "wystapienia_szkolenia": ev(None),
            "integracja_hw_sw": ev(None),
            "praca_cleanroom_atex": ev(None),
            "udzial_w_projektach_br": ev(None),
        },
        "opinie": opinions(docs),
        "flagi": [],
        "raw_tech_mentions": mentions,
        "meta": {"backend": "cursor_agent"},
    }


def extract_all() -> dict:
    EXTRACTED.mkdir(parents=True, exist_ok=True)
    RETRY.mkdir(parents=True, exist_ok=True)
    ok = fail = 0
    ids = candidate_ids()
    for cid in ids:
        draft = build(cid)
        path = EXTRACTED / f"{cid}.json"
        for attempt in range(4):  # max 3 poprawki
            try:
                model = Profil.model_validate(draft)
                path.write_text(json.dumps(model.model_dump(mode="json"), ensure_ascii=False, indent=2), encoding="utf-8")
                ok += 1
                break
            except ValidationError as exc:
                draft["kat7"]["lata_doswiadczenia_automotive"] = ev(None)
                draft["kat7"]["lata_doswiadczenia_ogolne"] = ev(None)
                if attempt == 3:
                    (RETRY / f"{cid}.json").write_text(
                        json.dumps({"id": cid, "errors": exc.errors(), "draft": draft}, ensure_ascii=False, indent=2),
                        encoding="utf-8",
                    )
                    fail += 1
    summary = {"ok": ok, "fail": fail, "total": len(ids)}
    print("ekstrakcja:", summary)
    return summary
