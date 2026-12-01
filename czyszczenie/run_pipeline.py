#!/usr/bin/env python3
"""Pelny pipeline: parse -> extract -> correct -> sqlite -> report."""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / ".pydeps"))
sys.path.insert(0, str(ROOT))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-parse", action="store_true")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--limit", type=int, default=None)
    args = ap.parse_args()

    if not args.skip_parse:
        from czyszczenie.parse_pdfs import parse_all_parallel
        print("=== PARSE ===")
        s = parse_all_parallel(limit=args.limit, workers=args.workers)
        print(json.dumps({k: s[k] for k in ("candidates", "docs", "workers")}, ensure_ascii=False))
        print("parse errors", len(s.get("errors") or []))

    print("=== EXTRACT ===")
    from czyszczenie.agent_extract import extract_all
    from czyszczenie.paths import candidate_ids
    ids = candidate_ids()
    if args.limit:
        ids = ids[: args.limit]
    es = extract_all(ids)
    print(es)

    print("=== CORRECT ===")
    from czyszczenie.correct_and_conflicts import process_all
    print(process_all())

    print("=== SQLITE ===")
    from czyszczenie.sqlite_load import load_all
    print(load_all())

    print("=== REPORT ===")
    from czyszczenie.quality_report import main as report_main
    report_main()


if __name__ == "__main__":
    main()
