"""Dobor 6-osobowego zespolu: 1 osoba na role, max suma score."""

from __future__ import annotations

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp


def optimize_team(rankings: dict[str, list[dict]], candidates: list[dict], pool: int = 20) -> dict:
    meta = {c["id"]: c for c in candidates}
    roles = list(rankings)
    pools = {}
    for role, rows in rankings.items():
        allowed = [r for r in rows if r.get("allowed")]
        pools[role] = (allowed or rows)[:pool]

    vars_meta = [(role, r) for role in roles for r in pools[role]]
    n = len(vars_meta)
    c = -np.array([float(r["score"]) for _, r in vars_meta])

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
    flags = np.array([1.0 if meta.get(r["id"], {}).get("flagi") else 0.0 for _, r in vars_meta])
    if flags.any():
        A.append(flags); lo.append(0.0); hi.append(2.0)

    res = milp(
        c=c,
        constraints=LinearConstraint(np.vstack(A), np.array(lo), np.array(hi)),
        bounds=Bounds(np.zeros(n), np.ones(n)),
        integrality=np.ones(n, dtype=int),
    )
    if not res.success:
        raise RuntimeError(res.message)

    team = []
    for j, val in enumerate(res.x):
        if val > 0.5:
            role, r = vars_meta[j]
            team.append({**r, "assigned_role": role})
    return {
        "method": "scipy_milp",
        "team": sorted(team, key=lambda x: x["assigned_role"]),
        "total_score": round(sum(m["score"] for m in team), 4),
    }
