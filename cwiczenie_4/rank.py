"""Cechy, guardrails must-have i ranking LGBMRanker (Learning-to-Rank)."""

from __future__ import annotations

import numpy as np
import lightgbm as lgb

from embed import cosine
from load import get

WAGI = {
    "In\u017cynier ROS": {"znajomosc_cpp": 0.95, "framework_ros2": 1.0, "algorytmy_slam": 0.9, "znajomosc_python": 0.85},
    "Konstruktor Mechanik": {"cad_solidworks": 1.0, "integracja_hw_sw": 0.75},
    "In\u017cynier Safety / ISO 26262": {"certyfikat_iso26262": 1.0, "lata_doswiadczenia_automotive": 0.9},
    "In\u017cynier Integracji i Test\u00f3w Poligonowych": {"praca_w_terenie_poligon": 1.0, "prawo_jazdy_b": 1.0},
    "Architekt Systemowy Autonomii": {"lata_doswiadczenia_automotive": 0.95, "znajomosc_cpp": 0.85, "framework_ros2": 0.8},
    "In\u017cynier System\u00f3w Wbudowanych": {"znajomosc_cpp": 0.9, "magistrale_can_ethernet": 0.95, "projektowanie_pcb": 0.9},
}

FEATURE_NAMES = [
    "cos_competence", "cos_behavior", "skill_match", "mean_confidence",
    "n_flags", "guard_penalty", "aplikuje_na_te_role", "offrole",
]


def guardrails(cand: dict, role: str) -> tuple[bool, float, list[str]]:
    reasons, penalty, hard = [], 0.0, False
    if cand.get("profil_realny"):
        reasons.append("profil spoza inzynierii")
        penalty += 0.45
        hard = True
    if cand["flagi"]:
        reasons.append(f"flagi={len(cand['flagi'])}")
        penalty += min(0.35, 0.12 * len(cand["flagi"]))

    cpp, ros = get(cand, "znajomosc_cpp"), get(cand, "framework_ros2")
    iso, auto = get(cand, "certyfikat_iso26262"), get(cand, "lata_doswiadczenia_automotive")
    pj, pol, chor = get(cand, "prawo_jazdy_b"), get(cand, "praca_w_terenie_poligon"), get(cand, "choroba_lokomocyjna")

    if role == "In\u017cynier ROS":
        if cpp is not None and float(cpp) < 4:
            reasons.append("C++ < 4"); hard = True; penalty += 0.5
        if ros is not None and float(ros) < 4:
            reasons.append("ROS2 < 4"); hard = True; penalty += 0.5
    if role == "In\u017cynier Safety / ISO 26262":
        if iso is False or iso is None:
            reasons.append("brak ISO 26262"); hard = True; penalty += 0.55
        if auto is not None and float(auto) < 2:
            reasons.append("automotive < 2 lat"); hard = True; penalty += 0.4
    if role == "Architekt Systemowy Autonomii":
        if auto is not None and float(auto) < 5:
            reasons.append("automotive < 5 lat"); hard = True; penalty += 0.35
    if role == "In\u017cynier Integracji i Test\u00f3w Poligonowych":
        if pj is False:
            reasons.append("brak prawa jazdy B"); hard = True; penalty += 0.5
        if pol is False:
            reasons.append("brak poligonu"); hard = True; penalty += 0.5
        if chor is True:
            reasons.append("choroba lokomocyjna"); hard = True; penalty += 0.8
    return (not hard), min(1.0, penalty), reasons


def skill_match(cand: dict, role: str) -> float:
    wagi = WAGI.get(role, {})
    if not wagi:
        return 0.0
    score = wsum = 0.0
    for name, w in wagi.items():
        wsum += w
        rec = cand["by_name"].get(name)
        if not rec or rec["value"] is None:
            continue
        val = rec["value"]
        if isinstance(val, bool):
            norm = 1.0 if val else 0.0
        else:
            try:
                fv = float(val)
            except Exception:
                continue
            norm = min(1.0, fv / 10.0) if "lata" in name else min(1.0, fv / 5.0)
        score += w * norm * max(rec["confidence"], 0.15)
    return score / wsum if wsum else 0.0


def features(candidates, role, arrays, role_index) -> np.ndarray:
    n = len(candidates)
    X = np.zeros((n, len(FEATURE_NAMES)))
    cc = cosine(arrays["competence"], arrays["roles"][role_index]).ravel()
    cb = cosine(arrays["behavior"], arrays["roles"][role_index]).ravel()
    for i, c in enumerate(candidates):
        allowed, pen, _ = guardrails(c, role)
        confs = [f["confidence"] for f in c["cechy"] if f["value"] is not None]
        X[i] = [
            cc[i], cb[i], skill_match(c, role),
            (sum(confs) / len(confs) if confs else 0.0),
            float(len(c["flagi"])), pen,
            1.0 if c["rola"] == role else 0.0,
            1.0 if c.get("profil_realny") else 0.0,
        ]
    return X


def relevance(row, allowed: bool) -> float:
    if not allowed or row[7] > 0.5:
        return 0.0
    return max(0.0, 0.35 * row[0] + 0.15 * max(0.0, row[1]) + 0.4 * row[2] + 0.1 * row[3] - 0.35 * row[5] + 0.08 * row[6])


class Ranker:
    def __init__(self):
        self.model = lgb.LGBMRanker(
            objective="lambdarank",
            n_estimators=80,
            learning_rate=0.08,
            num_leaves=15,
            min_child_samples=10,
            verbosity=-1,
            random_state=42,
        )
        self.backend = "LGBMRanker"

    def fit(self, candidates, arrays):
        Xs, ys, groups = [], [], []
        for i, role in enumerate(arrays["role_names"]):
            X = features(candidates, role, arrays, i)
            y = [int(relevance(X[j], guardrails(candidates[j], role)[0]) * 4) for j in range(len(candidates))]
            Xs.append(X)
            ys.append(y)
            groups.append(len(candidates))
        self.model.fit(np.vstack(Xs), np.concatenate(ys), group=groups)
        print("  ranker: LGBMRanker")
        return self

    def rank_role(self, role, candidates, arrays, k=10) -> list[dict]:
        i = arrays["role_names"].index(role)
        X = features(candidates, role, arrays, i)
        raw = np.asarray(self.model.predict(X), dtype=float)
        rows = []
        for j, c in enumerate(candidates):
            allowed, pen, reasons = guardrails(c, role)
            score = float(raw[j]) - 2.0 * pen - (5.0 if not allowed else 0.0)
            rows.append({
                "id": c["id"],
                "imie": c["imie"],
                "nazwisko": c["nazwisko"],
                "aplikowana_rola": c["rola"],
                "score": round(score, 4),
                "allowed": allowed,
                "guardrail_reasons": reasons,
                "features": {FEATURE_NAMES[t]: round(float(X[j, t]), 4) for t in range(len(FEATURE_NAMES))},
            })
        rows.sort(key=lambda r: r["score"], reverse=True)
        return rows[:k]
