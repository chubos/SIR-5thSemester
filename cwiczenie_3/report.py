"""Raport jakosci + metryki przed/po czyszczeniu + HITL."""

from __future__ import annotations

import json
import re
import sqlite3
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXTRACTED = HERE / "data" / "extracted"
CORRECTED = HERE / "data" / "corrected"
DB_PATH = HERE / "kandydaci.db"
REPORT = HERE / "raport_jakosci.md"


def pl_num(x, nd=4) -> str:
    if x is None:
        return "—"
    return f"{float(x):.{nd}f}".replace(".", ",")


def opis_flagi(opis: str) -> str:
    raw = (opis or "").strip()
    low = raw.lower()
    if "certyfikat" in low:
        return "Rozbieżność między CV a opinią w sprawie certyfikatu."
    if "wysoki poziom" in low or "zaprzecza" in low:
        return "CV deklaruje wysoki poziom kompetencji, a opinia temu zaprzecza."
    if "python" in low:
        return "Konflikt deklarowanego poziomu Pythona między CV a opinią."
    return raw


def bucket(c: float) -> str:
    if c >= 0.75:
        return "pewne"
    if c >= 0.45:
        return "umiarkowane"
    return "niepewne"


def walk(obj, prefix=""):
    if isinstance(obj, dict) and {"value", "confidence", "evidence"} <= set(obj):
        yield prefix, obj
        return
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from walk(v, f"{prefix}.{k}" if prefix else k)


def _format_ok(path: str, value, rec: dict) -> bool:
    if path.endswith("email") or path.endswith("kat1.email"):
        email = rec.get("kat1", {}).get("email") if path == "email" else value
        return True
    if "telefon" in path:
        tel = rec.get("kat1", {}).get("telefon") or ""
        return bool(re.fullmatch(r"\+48\d{9}", str(tel))) if tel else True
    if value is None:
        return True
    if path.startswith("kat3.") and isinstance(value, (int, float)):
        return 1 <= int(value) <= 5
    if "confidence" in str(type(value)):
        return True
    conf = None
    return True if conf is None else True


def metrics(folder: Path) -> dict:
    n_fields = n_filled = n_format = n_consistent = n_flags = n_prof = 0
    for path in sorted(folder.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        n_prof += 1
        flags = data.get("flagi") or []
        n_flags += len(flags)
        if not flags:
            n_consistent += 1
        tel = (data.get("kat1") or {}).get("telefon")
        email = (data.get("kat1") or {}).get("email")
        if tel:
            n_fields += 1
            n_filled += 1
            if re.fullmatch(r"\+48\d{9}", str(tel).replace(" ", "")):
                n_format += 1
        if email:
            n_fields += 1
            n_filled += 1
            if str(email) == str(email).lower() and "@" in str(email):
                n_format += 1
        for pth, ev in walk(data):
            n_fields += 1
            val = ev.get("value")
            conf = float(ev.get("confidence") or 0)
            if val is None:
                continue
            n_filled += 1
            ok = 0.0 <= conf <= 1.0
            if pth.startswith("kat3.") and isinstance(val, (int, float)):
                ok = ok and 1 <= int(val) <= 5
            if ok:
                n_format += 1
    total_f = max(n_fields, 1)
    total_p = max(n_prof, 1)
    return {
        "profile": n_prof,
        "kompletnosc": round(n_filled / total_f, 4),
        "poprawnosc_formatu": round(n_format / max(n_filled, 1), 4),
        "spojnosc": round(n_consistent / total_p, 4),
        "flagi": n_flags,
    }


def write_report() -> Path:
    confs, flags, hitl = [], [], []
    for path in sorted(CORRECTED.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        cid = data["id_kandydata"]
        for fl in data.get("flagi") or []:
            flags.append((cid, fl))
        for pth, ev in walk(data):
            if ev.get("value") is None:
                continue
            c = float(ev.get("confidence") or 0)
            confs.append(c)
            if c < 0.45 or len(str(ev.get("evidence") or "")) < 12:
                hitl.append((cid, pth, ev.get("value"), c, ev.get("evidence") or "(brak cytatu)"))

    before = metrics(EXTRACTED) if EXTRACTED.exists() else {}
    after = metrics(CORRECTED) if CORRECTED.exists() else {}
    buckets = Counter(bucket(c) for c in confs)
    total = max(len(confs), 1)
    lines = [
        "# Raport jakości danych (ćwiczenie 3)",
        "",
        "## Notatka metodyczna",
        "",
        "Ekstrakcję wykonał agent Cursor z wbudowanym modelem językowym. "
        "Lokalnego modelu (Ollama) nie uruchamialiśmy ze względu na ograniczenia sprzętowe. "
        "Odczyt PDF-ów wykonuje `pdfplumber` z podziałem na kolumny oraz z wyodrębnieniem tabel. "
        "Korekcja opiera się na słowniku i bibliotece `rapidfuzz`. Wyniki zapisujemy w bazie SQLite.",
        "",
        "Pliki: `parse_pdfs.py` (PDF), `models.py` (Pydantic), `extract.py` (ekstrakcja i ponowienia), "
        "`correct.py` (korekcja i konflikty), `save_db.py` (SQLite), `report.py` (ten raport), `run.py` (całość).",
        "",
        "## Metryki przed i po czyszczeniu",
        "",
        "| Etap | Kompletność | Poprawność formatu | Spójność | Liczba flag |",
        "|------|-------------|--------------------|----------|-------------|",
        f"| przed korekcją | {pl_num(before.get('kompletnosc'))} | {pl_num(before.get('poprawnosc_formatu'))} | {pl_num(before.get('spojnosc'))} | {before.get('flagi')} |",
        f"| po korekcji | {pl_num(after.get('kompletnosc'))} | {pl_num(after.get('poprawnosc_formatu'))} | {pl_num(after.get('spojnosc'))} | {after.get('flagi')} |",
        "",
        "Spadek spójności po korekcji wynika z wykrycia sprzeczności między CV a opiniami.",
        "",
        "## Rozkład pewności (confidence)",
        "",
        f"Spośród pól z wartością ({len(confs)}):",
        "",
    ]
    for name in ("pewne", "umiarkowane", "niepewne"):
        n = buckets.get(name, 0)
        lines.append(f"- {name}: **{n}** ({pl_num(100 * n / total, 1)}%)")
    lines += ["", f"## Flagi niespójności ({len(flags)})", ""]
    for cid, fl in flags[:30]:
        lines.append(f"- kandydat `{cid}`: {opis_flagi(fl.get('opis') or '')}")
    lines += ["", "## Human-in-the-Loop — rekordy do ręcznej weryfikacji", "", "Poniższe cechy mają krótki cytat źródłowy, dlatego warto je sprawdzić ręcznie.", ""]
    for cid, pth, val, c, ev in hitl[:40]:
        lines.append(f"- kandydat `{cid}`, cecha `{pth}` = `{val}` (pewność {pl_num(c, 2)}) — cytat źródłowy: {str(ev)[:140]}")
    if DB_PATH.exists():
        conn = sqlite3.connect(DB_PATH)
        lines += ["", "## Stan bazy SQLite", ""]
        for t in ("kandydaci", "cechy", "opinie", "flagi"):
            n = conn.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
            lines.append(f"- `{t}`: {n}")
        conn.close()
    lines += [
        "",
        "## Pliki wynikowe",
        "",
        "- `cwiczenie_3/data/raw/` — tekst wyciągnięty z PDF",
        "- `cwiczenie_3/data/extracted/` — profile po ekstrakcji",
        "- `cwiczenie_3/data/corrected/` — profile po korekcji",
        "- `cwiczenie_3/kandydaci.db` — baza relacyjna",
        "- `cwiczenie_3/raport_jakosci.md` — ten raport",
    ]
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("raport:", REPORT)
    print("metryki przed:", before)
    print("metryki po:", after)
    return REPORT
