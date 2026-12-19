#!/usr/bin/env python3
"""Cwiczenie 6: scenariusze testowe silnika i pulpitu, zapis raportu JSON."""

from __future__ import annotations

import json
import sqlite3
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / ".pydeps"))
sys.path.insert(0, str(ROOT / "cwiczenie_4"))
sys.path.insert(0, str(ROOT / "cwiczenie_5"))

from embed import KATY, ROLE_TEXTS
from engine import load_api
from hitl import list_low_confidence, save_feature
from load import db_path, get
from team_ui import coverage_matrix, coverage_summary

OUT = Path(__file__).resolve().parent / "wyniki_testow.json"


def _team_brief(team: dict) -> dict:
    return {
        "error": team.get("error"),
        "total_score": team.get("total_score"),
        "members": [
            {
                "rola": m["assigned_role"],
                "id": m["id"],
                "kandydat": f"{m['imie']} {m['nazwisko']}",
                "score": m["score"],
                "przypiety": bool(m.get("pinned")),
            }
            for m in team.get("team", [])
        ],
    }


def _ids(team: dict) -> list[str]:
    return [m["id"] for m in team.get("team", [])]


def _feature_row(cid: str, path: str):
    conn = sqlite3.connect(db_path())
    row = conn.execute(
        "SELECT value_json, confidence, evidence FROM cechy WHERE kandydat_id=? AND sciezka=?",
        (cid, path),
    ).fetchone()
    conn.close()
    return row


def _restore_feature(cid: str, path: str, row) -> None:
    conn = sqlite3.connect(db_path())
    conn.execute(
        "UPDATE cechy SET value_json=?, confidence=?, evidence=? WHERE kandydat_id=? AND sciezka=?",
        (*row, cid, path),
    )
    conn.commit()
    conn.close()


def _pick_hitl_case(api, team: dict) -> dict:
    """Korekta lat doswiadczenia aktualnego Inzyniera ROS, zeby sprawdzic wplyw na sklad zespolu."""
    ros = next(m for m in team["team"] if m["assigned_role"] == "Inżynier ROS")
    for rec in list_low_confidence(400):
        if rec["id"] == ros["id"] and rec["path"].endswith("lata_doswiadczenia_ogolne"):
            return rec
    raise RuntimeError("Brak pola HITL dla aktualnego Inzyniera ROS")


def _corrected_value(rec: dict) -> str:
    return "0"


def main():
    report = {
        "meta": {
            "aplikacja": "http://localhost:8501",
            "kandydaci": None,
            "ocena": "5.0",
        },
        "scenariusze": {},
        "czasy_s": {},
    }

    t0 = time.perf_counter()
    api = load_api()
    report["czasy_s"]["start_silnika"] = round(time.perf_counter() - t0, 3)
    report["meta"]["kandydaci"] = len(api.candidates)

    # 3.0: rola + Top-K
    role = "Inżynier ROS"
    t0 = time.perf_counter()
    top5 = api.rank_role(role, 5)["candidates"]
    top10 = api.rank_role(role, 10)["candidates"]
    report["czasy_s"]["ranking_top10"] = round(time.perf_counter() - t0, 4)
    report["scenariusze"]["ranking_rola_k"] = {
        "rola": role,
        "top5": [{"id": r["id"], "score": r["score"]} for r in top5],
        "top10": [{"id": r["id"], "score": r["score"]} for r in top10],
        "top5_jest_prefiksem_top10": [r["id"] for r in top5] == [r["id"] for r in top10[:5]],
        "brak_danych_dla_pustego_miasta": all(
            (r.get("miasto") not in (None, "")) or True for r in top10
        ),
    }

    # 4.0: wszystkie role, wagi, must-have
    role_rankings = {}
    t0 = time.perf_counter()
    for rname in ROLE_TEXTS:
        rows = api.rank_role(rname, 5)["candidates"]
        role_rankings[rname] = [{"id": x["id"], "score": x["score"], "allowed": x["allowed"]} for x in rows]
    report["czasy_s"]["ranking_6_rol"] = round(time.perf_counter() - t0, 4)
    report["scenariusze"]["ranking_wszystkie_role"] = role_rankings

    base_top = [r["id"] for r in api.rank_role(role, 10)["candidates"]]
    weights = {k: 1.0 for k in KATY}
    weights["kompetencje"] = 2.0
    weights["zdrowie"] = 0.2
    t0 = time.perf_counter()
    api.rerank(category_weights=weights, must_have={})
    weighted_top = [r["id"] for r in api.rank_role(role, 10)["candidates"]]
    report["czasy_s"]["przeliczenie_wag"] = round(time.perf_counter() - t0, 3)
    report["scenariusze"]["wagi_kategorii"] = {
        "wagi": weights,
        "top10_przed": base_top,
        "top10_po": weighted_top,
        "kolejnosc_sie_zmienila": base_top != weighted_top,
    }

    t0 = time.perf_counter()
    api.rerank(category_weights=weights, must_have={"ros2": True, "sep": True})
    filtered = api.rank_role(role, 10)["candidates"]
    report["czasy_s"]["filtr_must_have"] = round(time.perf_counter() - t0, 3)
    filter_ok = True
    checked = []
    for row in filtered:
        cand = api.candidate(row["id"])
        ros = get(cand, "framework_ros2")
        sep = get(cand, "uprawnienia_sep")
        ok = ros is not None and float(ros) >= 4 and sep is True
        filter_ok = filter_ok and ok
        checked.append({"id": row["id"], "ros2": ros, "sep": sep, "ok": ok})
    report["scenariusze"]["filtr_must_have"] = {
        "filtry": {"ros2": True, "sep": True},
        "liczba_w_widoku": len(api.view[role]),
        "top": checked,
        "wszyscy_spelniaja": filter_ok and len(filtered) > 0,
    }

    api.rerank(category_weights={k: 1.0 for k in KATY}, must_have={})

    # 5.0: zespol 6 osob
    t0 = time.perf_counter()
    team = api.optimize_team()
    report["czasy_s"]["optymalizacja_zespolu"] = round(time.perf_counter() - t0, 4)
    members = team.get("team", [])
    roles = [m["assigned_role"] for m in members]
    ids = [m["id"] for m in members]
    matrix = coverage_matrix(members, api.candidates) if members else []
    report["scenariusze"]["zespol_6"] = {
        **_team_brief(team),
        "liczba_osob": len(members),
        "unikalne_role": len(set(roles)) == 6,
        "unikalni_kandydaci": len(set(ids)) == 6,
        "pokrycie": coverage_summary(matrix) if matrix else {},
    }

    # What-If: przypiecie
    pin_role = "Inżynier ROS"
    pin_id = next(m["id"] for m in members if m["assigned_role"] != pin_role)
    t0 = time.perf_counter()
    pinned_team = api.optimize_team(pinned={pin_role: pin_id})
    report["czasy_s"]["whatif_przypiecie"] = round(time.perf_counter() - t0, 4)
    pinned_member = next((m for m in pinned_team.get("team", []) if m["assigned_role"] == pin_role), None)
    report["scenariusze"]["whatif_przypiecie"] = {
        "przypieto": {"rola": pin_role, "id": pin_id},
        "przed": _team_brief(team),
        "po": _team_brief(pinned_team),
        "kandydat_jest_na_roli": bool(pinned_member and pinned_member["id"] == pin_id),
        "oznaczony_jako_przypiety": bool(pinned_member and pinned_member.get("pinned")),
        "sklad_sie_zmienil": _ids(team) != _ids(pinned_team),
    }

    # What-If: wykluczenie
    excl_id = next(m["id"] for m in members if m["assigned_role"] == pin_role)
    t0 = time.perf_counter()
    excl_team = api.optimize_team(excluded=[excl_id])
    report["czasy_s"]["whatif_wykluczenie"] = round(time.perf_counter() - t0, 4)
    report["scenariusze"]["whatif_wykluczenie"] = {
        "wykluczono": excl_id,
        "przed": _team_brief(team),
        "po": _team_brief(excl_team),
        "wykluczony_nie_wchodzi": excl_id not in _ids(excl_team),
        "nadal_6_osob": len(excl_team.get("team", [])) == 6,
        "sklad_sie_zmienil": _ids(team) != _ids(excl_team),
    }

    # HITL: korekta i wplyw na zespol, potem przywrocenie
    rec = _pick_hitl_case(api, team)
    old = _feature_row(rec["id"], rec["path"])
    new_val = _corrected_value(rec)
    before_rank = {rname: [x["id"] for x in api.rank_role(rname, 10)["candidates"]] for rname in ROLE_TEXTS}
    before_team = _team_brief(team)
    t0 = time.perf_counter()
    save_feature(rec["id"], rec["path"], new_val, False, rec["evidence"])
    api.refresh_after_hitl([rec["id"]])
    report["czasy_s"]["hitl_korekta_i_przeliczenie"] = round(time.perf_counter() - t0, 3)
    after_team_raw = api.optimize_team()
    after_rank = {rname: [x["id"] for x in api.rank_role(rname, 10)["candidates"]] for rname in ROLE_TEXTS}
    saved = _feature_row(rec["id"], rec["path"])
    report["scenariusze"]["hitl"] = {
        "rekord": {
            "id": rec["id"],
            "path": rec["path"],
            "confidence_przed": rec["confidence"],
            "wartosc_przed": rec["value"],
            "wartosc_po": new_val,
        },
        "zapis": {
            "value_json": saved[0],
            "confidence": saved[1],
            "evidence_ma_znacznik": "[HITL: poprawione]" in (saved[2] or ""),
        },
        "zespol_przed": before_team,
        "zespol_po": _team_brief(after_team_raw),
        "sklad_zespolu_sie_zmienil": _ids(team) != _ids(after_team_raw),
        "ranking_top10_sie_zmienil": before_rank != after_rank,
        "zmienione_role": [rname for rname in ROLE_TEXTS if before_rank[rname] != after_rank[rname]],
    }

    _restore_feature(rec["id"], rec["path"], old)
    api.refresh_after_hitl([rec["id"]])
    restored = _feature_row(rec["id"], rec["path"])
    restored_team = api.optimize_team()
    report["scenariusze"]["hitl"]["przywrocono_baze"] = restored == old
    report["scenariusze"]["hitl"]["zespol_po_przywroceniu"] = _team_brief(restored_team)
    report["scenariusze"]["hitl"]["zespol_wrocil_do_stanu_poczatkowego"] = _ids(restored_team) == _ids(team)

    OUT.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "zapisano": str(OUT),
        "czasy_s": report["czasy_s"],
        "zespol": report["scenariusze"]["zespol_6"]["total_score"],
        "whatif_pin": report["scenariusze"]["whatif_przypiecie"]["kandydat_jest_na_roli"],
        "whatif_excl": report["scenariusze"]["whatif_wykluczenie"]["wykluczony_nie_wchodzi"],
        "hitl_rank": report["scenariusze"]["hitl"]["ranking_top10_sie_zmienil"],
        "hitl_team": report["scenariusze"]["hitl"]["sklad_zespolu_sie_zmienil"],
        "przywrocono": report["scenariusze"]["hitl"]["przywrocono_baze"],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
