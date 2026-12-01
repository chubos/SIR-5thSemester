#!/usr/bin/env python3
"""Layout-aware ekstrakcja tekstu z PDF (pdfplumber + podzia? kolumn)."""

from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / ".pydeps"))

import pdfplumber

from czyszczenie.paths import (
    DOC_TYPES,
    RAW_DIR,
    candidate_ids,
    pdf_path,
)


def _cluster_columns(words: list[dict], page_width: float) -> dict[str, list[dict]]:
    """Dzieli slowa na lewa/prawa kolumne (sidebar vs main)."""
    if not words:
        return {"main": []}

    cut = page_width * 0.32
    left = [w for w in words if w["x0"] < cut]
    right = [w for w in words if w["x0"] >= cut]
    if len(left) >= 12 and len(right) >= 20:
        return {"sidebar": left, "main": right}

    mid = page_width / 2
    left = [w for w in words if w["x0"] < mid - 15]
    right = [w for w in words if w["x0"] >= mid - 15]
    if left and right:
        left_max = max(w["x1"] for w in left)
        right_min = min(w["x0"] for w in right)
        gap = right_min - left_max
        left_span = left_max - min(w["x0"] for w in left)
        if gap > 20 and left_span < page_width * 0.42:
            return {"sidebar": left, "main": right}
        if gap > 20 and (page_width - right_min) < page_width * 0.42:
            return {"main": left, "sidebar": right}
    return {"main": words}


def _words_to_text(words: list[dict]) -> str:
    if not words:
        return ""
    rows: dict[int, list[dict]] = defaultdict(list)
    for w in words:
        key = int(round(w["top"] / 3.0) * 3)
        rows[key].append(w)
    lines = []
    for y in sorted(rows):
        row = sorted(rows[y], key=lambda w: w["x0"])
        line = " ".join(w["text"] for w in row)
        line = re.sub(r"[ \t]+", " ", line).strip()
        if line:
            lines.append(line)
    return "\n".join(lines)


def extract_document(path: Path) -> dict[str, Any]:
    sections: dict[str, list[str]] = defaultdict(list)
    layout_pages: list[dict] = []
    full_plain: list[str] = []

    with pdfplumber.open(path) as pdf:
        for i, page in enumerate(pdf.pages):
            words = page.extract_words(
                x_tolerance=2,
                y_tolerance=3,
                keep_blank_chars=False,
                use_text_flow=False,
            ) or []
            clustered = _cluster_columns(words, float(page.width))
            page_layout = {"page": i + 1, "width": page.width, "height": page.height, "regions": {}}
            for region, wds in clustered.items():
                text = _words_to_text(wds)
                page_layout["regions"][region] = {
                    "n_words": len(wds),
                    "preview": text[:200],
                }
                if text:
                    sections[region].append(text)
            # Fallback plain (kolejno?? czytania pdfplumber)
            plain = page.extract_text() or ""
            plain = re.sub(r"[ \t]+", " ", plain)
            plain = re.sub(r"\n{3,}", "\n\n", plain).strip()
            if plain:
                full_plain.append(plain)
            layout_pages.append(page_layout)

    md_parts = []
    if sections.get("sidebar"):
        md_parts.append("## SIDEBAR\n\n" + "\n\n".join(sections["sidebar"]))
    if sections.get("main"):
        md_parts.append("## MAIN\n\n" + "\n\n".join(sections["main"]))
    if not md_parts and full_plain:
        md_parts.append("## MAIN\n\n" + "\n\n".join(full_plain))

    return {
        "text_md": "\n\n".join(md_parts).strip() + "\n",
        "plain": "\n\n".join(full_plain).strip() + "\n",
        "layout": {"pages": layout_pages, "regions": list(sections.keys())},
    }


def parse_all(limit: int | None = None) -> dict[str, Any]:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    ids = candidate_ids()
    if limit:
        ids = ids[:limit]
    summary = {"candidates": len(ids), "docs": 0, "errors": []}

    for cid in ids:
        out_dir = RAW_DIR / cid
        out_dir.mkdir(parents=True, exist_ok=True)
        index = {"id": cid, "documents": {}}
        for doc in DOC_TYPES:
            src = pdf_path(cid, doc)
            if not src.exists():
                summary["errors"].append(f"brak {src.name}")
                continue
            try:
                result = extract_document(src)
            except Exception as exc:  # noqa: BLE001
                summary["errors"].append(f"{src.name}: {exc}")
                continue
            (out_dir / f"{doc}.md").write_text(result["text_md"], encoding="utf-8")
            (out_dir / f"{doc}.txt").write_text(result["plain"], encoding="utf-8")
            (out_dir / f"{doc}_layout.json").write_text(
                json.dumps(result["layout"], ensure_ascii=False, indent=2),
                encoding="utf-8",
            )
            index["documents"][doc] = {
                "chars_md": len(result["text_md"]),
                "chars_plain": len(result["plain"]),
                "regions": result["layout"]["regions"],
            }
            summary["docs"] += 1
        (out_dir / "index.json").write_text(
            json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        print(f"{cid}: {len(index['documents'])} docs")

    (RAW_DIR / "_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return summary



def _parse_one_candidate(cid: str) -> dict:
    """Worker: parse all docs for one candidate. Returns summary fragment."""
    import json
    from czyszczenie.paths import DOC_TYPES, RAW_DIR, pdf_path

    out_dir = RAW_DIR / cid
    out_dir.mkdir(parents=True, exist_ok=True)
    index = {"id": cid, "documents": {}}
    errors = []
    docs = 0
    for doc in DOC_TYPES:
        src = pdf_path(cid, doc)
        if not src.exists():
            errors.append(f"brak {cid}_{doc}")
            continue
        try:
            result = extract_document(src)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{src.name}: {exc}")
            continue
        (out_dir / f"{doc}.md").write_text(result["text_md"], encoding="utf-8")
        (out_dir / f"{doc}.txt").write_text(result["plain"], encoding="utf-8")
        (out_dir / f"{doc}_layout.json").write_text(
            json.dumps(result["layout"], ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        index["documents"][doc] = {
            "chars_md": len(result["text_md"]),
            "chars_plain": len(result["plain"]),
            "regions": result["layout"]["regions"],
        }
        docs += 1
    (out_dir / "index.json").write_text(
        json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return {"id": cid, "docs": docs, "errors": errors}


def parse_all_parallel(limit: int | None = None, workers: int = 4) -> dict:
    from concurrent.futures import ThreadPoolExecutor, as_completed
    import json

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    ids = candidate_ids()
    if limit:
        ids = ids[:limit]
    summary = {"candidates": len(ids), "docs": 0, "errors": [], "workers": workers}
    done = 0
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(_parse_one_candidate, cid): cid for cid in ids}
        for fut in as_completed(futs):
            cid = futs[fut]
            try:
                res = fut.result()
            except Exception as exc:  # noqa: BLE001
                summary["errors"].append(f"{cid}: {exc}")
                continue
            summary["docs"] += res["docs"]
            summary["errors"].extend(res["errors"])
            done += 1
            if done % 20 == 0 or done == len(ids):
                print(f"parsed {done}/{len(ids)} candidates, docs={summary['docs']}")
    (RAW_DIR / "_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return summary


def main():
    args = sys.argv[1:]
    limit = None
    workers = 4
    parallel = True
    for a in args:
        if a == "--serial":
            parallel = False
        elif a.startswith("--workers="):
            workers = int(a.split("=", 1)[1])
        else:
            limit = int(a)
    if parallel:
        summary = parse_all_parallel(limit=limit, workers=workers)
    else:
        summary = parse_all(limit=limit)
    print(json.dumps({k: summary[k] for k in summary if k != "errors"}, ensure_ascii=False, indent=2))
    print("errors", len(summary.get("errors") or []))



if __name__ == "__main__":
    main()
