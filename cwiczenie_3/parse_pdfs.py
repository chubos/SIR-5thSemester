"""Odczyt PDF: pdfplumber, kolumny (sidebar / main) oraz tabele."""

from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / ".pydeps"))

import pdfplumber

HERE = Path(__file__).resolve().parent
PDF_DIR = ROOT / "Kandydaci_wszyscy"
if not PDF_DIR.exists():
    PDF_DIR = ROOT / "Kandydaci"
RAW_DIR = HERE / "data" / "raw"
DOC_TYPES = ("CV", "LM", "O1", "O2", "O3", "O4")
ALIASES = {"O1": ("O1", "01"), "O2": ("O2", "02"), "O3": ("O3", "03"), "O4": ("O4", "04")}


def candidate_ids() -> list[str]:
    return sorted({p.name.split("_")[0] for p in PDF_DIR.glob("*.pdf") if "_" in p.name})


def pdf_path(cid: str, doc: str) -> Path:
    for name in ALIASES.get(doc, (doc,)):
        p = PDF_DIR / f"{cid}_{name}.pdf"
        if p.exists():
            return p
    return PDF_DIR / f"{cid}_{doc}.pdf"


def _kolumny(words, width):
    if not words:
        return {"main": []}
    cut = width * 0.32
    left = [w for w in words if w["x0"] < cut]
    right = [w for w in words if w["x0"] >= cut]
    if len(left) >= 12 and len(right) >= 20:
        return {"sidebar": left, "main": right}
    return {"main": words}


def _tekst(words) -> str:
    rows = defaultdict(list)
    for w in words:
        rows[int(round(w["top"] / 3.0) * 3)].append(w)
    lines = []
    for y in sorted(rows):
        line = " ".join(w["text"] for w in sorted(rows[y], key=lambda x: x["x0"]))
        line = re.sub(r"[ \t]+", " ", line).strip()
        if line:
            lines.append(line)
    return "\n".join(lines)


def _tabele(page) -> str:
    rows = []
    for table in page.extract_tables() or []:
        for row in table:
            cells = [re.sub(r"\s+", " ", (c or "")).strip() for c in row]
            line = " | ".join(c for c in cells if c)
            if line:
                rows.append(line)
    return "\n".join(rows)


def extract_pdf(path: Path) -> dict:
    sidebar, main, plain = [], [], []
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            words = page.extract_words(x_tolerance=2, y_tolerance=3) or []
            cols = _kolumny(words, float(page.width))
            if cols.get("sidebar"):
                sidebar.append(_tekst(cols["sidebar"]))
            chunk = _tekst(cols.get("main") or words)
            tab = _tabele(page)
            if tab:
                chunk = (chunk + "\n\n## TABELE\n" + tab).strip()
            main.append(chunk)
            t = page.extract_text() or ""
            if t.strip():
                plain.append(t.strip())
    md = ""
    if sidebar:
        md += "## SIDEBAR\n\n" + "\n\n".join(sidebar) + "\n\n"
    md += "## MAIN\n\n" + "\n\n".join(main) + "\n"
    return {"md": md, "plain": "\n\n".join(plain) + "\n"}


def parse_all(skip_existing: bool = True) -> dict:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    ids = candidate_ids()
    summary = {"kandydaci": len(ids), "dokumenty": 0, "pominiete": 0, "bledy": []}
    for i, cid in enumerate(ids, 1):
        out = RAW_DIR / cid
        out.mkdir(parents=True, exist_ok=True)
        if skip_existing and (out / "CV.txt").exists():
            summary["pominiete"] += 1
            continue
        for doc in DOC_TYPES:
            src = pdf_path(cid, doc)
            if not src.exists():
                summary["bledy"].append(f"brak {cid}_{doc}")
                continue
            try:
                res = extract_pdf(src)
            except Exception as exc:
                summary["bledy"].append(f"{src.name}: {exc}")
                continue
            (out / f"{doc}.md").write_text(res["md"], encoding="utf-8")
            (out / f"{doc}.txt").write_text(res["plain"], encoding="utf-8")
            summary["dokumenty"] += 1
        if i % 40 == 0 or i == len(ids):
            print(f"  PDF {i}/{len(ids)}")
    (RAW_DIR / "_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    return summary
