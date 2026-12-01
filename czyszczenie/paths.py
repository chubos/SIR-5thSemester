from pathlib import Path
import os

ROOT = Path(__file__).resolve().parent.parent
# Domyslnie pelny zestaw; nadpisz: KANDYDACI_DIR=Kandydaci
_kand = os.environ.get("KANDYDACI_DIR", "Kandydaci_wszyscy")
KANDYDACI_DIR = Path(_kand) if Path(_kand).is_absolute() else ROOT / _kand
DATA_DIR = ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
EXTRACTED_DIR = DATA_DIR / "extracted"
CORRECTED_DIR = DATA_DIR / "corrected"
RETRY_DIR = DATA_DIR / "retry"
METRICS_DIR = DATA_DIR / "metrics"
DB_PATH = ROOT / "kandydaci.db"
REPORT_PATH = ROOT / "raport_jakosci.md"

DOC_TYPES = ("CV", "LM", "O1", "O2", "O3", "O4")

# Alias nazw opinii stosowany przez czesc zespolow (01..04 zamiast O1..O4)
DOC_ALIASES = {
    "CV": ("CV",),
    "LM": ("LM",),
    "O1": ("O1", "01", "Opinia1", "opinia1"),
    "O2": ("O2", "02", "Opinia2", "opinia2"),
    "O3": ("O3", "03", "Opinia3", "opinia3"),
    "O4": ("O4", "04", "Opinia4", "opinia4"),
}


def candidate_ids() -> list[str]:
    ids = sorted(
        {
            p.name.split("_")[0]
            for p in KANDYDACI_DIR.glob("*.pdf")
            if "_" in p.name
        }
    )
    return ids


def pdf_path(cid: str, doc: str) -> Path:
    """Zwraca sciezke do PDF; respektuje aliasy O1<->01."""
    for alias in DOC_ALIASES.get(doc, (doc,)):
        p = KANDYDACI_DIR / f"{cid}_{alias}.pdf"
        if p.exists():
            return p
    return KANDYDACI_DIR / f"{cid}_{doc}.pdf"
