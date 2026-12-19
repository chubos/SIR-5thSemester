"""Dobor zespolu 6 osob z przypieciem i wykluczeniem kandydatow."""

from __future__ import annotations

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp


def _finite(score) -> float:
    try:
        value = float(score)
    except (TypeError, ValueError):
        return -1e6
    return value if np.isfinite(value) else -1e6


def optimize_team(
    rankings: dict[str, list[dict]],
    candidates: list[dict],
    pool: int = 20,
    pinned: dict[str, str] | None = None,
    excluded: set[str] | list[str] | None = None,
) -> dict:
    meta = {c["id"]: c for c in candidates}
    roles = list(rankings)
    pinned = dict(pinned or {})
    excluded = set(excluded or [])
    pinned_ids = set(pinned.values())
    if pinned_ids & excluded:
        return {"method": "scipy_milp", "team": [], "total_score": 0.0, "error": "kandydat przypiety i wykluczony"}
    if len(pinned_ids) != len(pinned):
        return {"method": "scipy_milp", "team": [], "total_score": 0.0, "error": "ten sam kandydat przypiety do dwoch rol"}

    pools = {}
    by_role_id = {role: {r["id"]: r for r in rows} for role, rows in rankings.items()}
    for role, rows in rankings.items():
        if role in pinned:
            cid = pinned[role]
            rec = by_role_id[role].get(cid)
            if rec is None:
                return {"method": "scipy_milp", "team": [], "total_score": 0.0, "error": f"brak {cid} w rankingu {role}"}
            pools[role] = [rec]
            continue
        allowed = [r for r in rows if r.get("allowed") and r["id"] not in excluded and r["id"] not in pinned_ids]
        fallback = [r for r in rows if r["id"] not in excluded and r["id"] not in pinned_ids]
        pools[role] = (allowed or fallback)[:pool]
        if not pools[role]:
            return {"method": "scipy_milp", "team": [], "total_score": 0.0, "error": f"brak kandydatow na role {role}"}

    vars_meta = [(role, r) for role in roles for r in pools[role]]
    n = len(vars_meta)
    if n == 0:
        return {"method": "scipy_milp", "team": [], "total_score": 0.0, "error": "pusty zbior kandydatow"}
    c = -np.array([_finite(r["score"]) for _, r in vars_meta], dtype=float)

    A, lo, hi = [], [], []
    for role in roles:
        row = np.array([1.0 if rr == role else 0.0 for rr, _ in vars_meta])
        A.append(row); lo.append(1.0); hi.append(1.0)
    for cid in sorted({r["id"] for _, r in vars_meta}):
        row = np.array([1.0 if r["id"] == cid else 0.0 for _, r in vars_meta])
        A.append(row); lo.append(0.0); hi.append(1.0)
    off = np.array([1.0 if meta.get(r["id"], {}).get("profil_realny") else 0.0 for _, r in vars_meta])
    if off.any():
        A.append(off); lo.append(0.0); hi.append(0.0)
    flags = np.array([
        0.0 if r["id"] in pinned_ids else (1.0 if meta.get(r["id"], {}).get("flagi") else 0.0)
        for _, r in vars_meta
    ])
    if flags.any():
        A.append(flags); lo.append(0.0); hi.append(2.0)

    res = milp(
        c=c,
        constraints=LinearConstraint(np.vstack(A), np.array(lo), np.array(hi)),
        bounds=Bounds(np.zeros(n), np.ones(n)),
        integrality=np.ones(n, dtype=int),
    )
    if not res.success:
        return {"method": "scipy_milp", "team": [], "total_score": 0.0, "error": res.message}

    team = []
    for j, val in enumerate(res.x):
        if val > 0.5:
            role, r = vars_meta[j]
            team.append({**r, "assigned_role": role, "pinned": r["id"] in pinned_ids})
    return {
        "method": "scipy_milp",
        "team": sorted(team, key=lambda x: x["assigned_role"]),
        "total_score": round(sum(_finite(m["score"]) for m in team), 4),
        "pinned": pinned,
        "excluded": sorted(excluded),
    }
