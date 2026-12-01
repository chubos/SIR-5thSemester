#!/usr/bin/env python3
"""Walidacja draftów ekstrakcji + kolejka retry."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / ".pydeps"))
sys.path.insert(0, str(ROOT))

from pydantic import ValidationError

from czyszczenie.models import ProfilKandydataExtracted
from czyszczenie.paths import EXTRACTED_DIR, RETRY_DIR


def validate_one(path: Path) -> dict:
    raw = json.loads(path.read_text(encoding="utf-8"))
    cid = raw.get("id_kandydata", path.stem)
    try:
        model = ProfilKandydataExtracted.model_validate(raw)
        out = {
            "id": cid,
            "ok": True,
            "errors": [],
            "model": model.model_dump(mode="json"),
        }
        retry_path = RETRY_DIR / f"{cid}.json"
        if retry_path.exists():
            retry_path.unlink()
        return out
    except ValidationError as exc:
        payload = {
            "id": cid,
            "ok": False,
            "errors": exc.errors(),
            "message": str(exc),
            "draft": raw,
        }
        RETRY_DIR.mkdir(parents=True, exist_ok=True)
        (RETRY_DIR / f"{cid}.json").write_text(
            json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        return payload


def validate_all() -> dict:
    EXTRACTED_DIR.mkdir(parents=True, exist_ok=True)
    RETRY_DIR.mkdir(parents=True, exist_ok=True)
    files = sorted(EXTRACTED_DIR.glob("*.json"))
    results = []
    for path in files:
        if path.name.startswith("_"):
            continue
        results.append(validate_one(path))
    summary = {
        "total": len(results),
        "ok": sum(1 for r in results if r["ok"]),
        "fail": sum(1 for r in results if not r["ok"]),
        "failed_ids": [r["id"] for r in results if not r["ok"]],
    }
    (RETRY_DIR / "_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return summary


def main():
    if len(sys.argv) > 1:
        path = Path(sys.argv[1])
        result = validate_one(path)
        print(json.dumps({k: result[k] for k in ("id", "ok", "errors")}, ensure_ascii=False, indent=2))
        sys.exit(0 if result["ok"] else 1)
    summary = validate_all()
    sys.exit(0 if summary["fail"] == 0 else 1)


if __name__ == "__main__":
    main()
