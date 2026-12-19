"""Macierz pokrycia obszarow zespolu."""

from __future__ import annotations

AREAS = {
    "Computer Vision": ["znajomosc_python", "algorytmy_slam"],
    "LiDAR/SLAM": ["algorytmy_slam"],
    "ROS2": ["framework_ros2"],
    "Embedded": ["projektowanie_pcb", "magistrale_can_ethernet", "systemy_rtos_linux"],
    "Mechanika": ["cad_solidworks"],
    "Safety ISO 26262": ["certyfikat_iso26262"],
}


def _ok(rec) -> bool:
    if not rec or rec.get("value") is None:
        return False
    val = rec["value"]
    if isinstance(val, bool):
        return val
    try:
        fv = float(val)
    except Exception:
        return False
    if "lata" in rec.get("name", ""):
        return fv >= 2
    return fv >= 3


def coverage_matrix(team: list[dict], candidates: list[dict]) -> list[dict]:
    by_id = {c["id"]: c for c in candidates}
    rows = []
    for member in team:
        cand = by_id.get(member["id"], {})
        row = {
            "rola": member.get("assigned_role"),
            "kandydat": f"{member.get('imie', '')} {member.get('nazwisko', '')}".strip(),
            "id": member.get("id"),
        }
        for area, names in AREAS.items():
            row[area] = any(_ok(cand.get("by_name", {}).get(n)) for n in names)
        rows.append(row)
    return rows


def coverage_summary(matrix: list[dict]) -> dict:
    out = {}
    for area in AREAS:
        out[area] = any(row.get(area) for row in matrix)
    return out
