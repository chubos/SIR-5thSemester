"""Uzasadnienie decyzji: dekompozycja 7 kategorii oraz wartosci SHAP cech rankera."""

from __future__ import annotations

import numpy as np

from embed import KATY, cosine
from rank import FEATURE_NAMES, features


def category_contributions(cand: dict, role: str, arrays: dict, index: int) -> list[dict]:
    role_i = arrays["role_names"].index(role)
    role_vec = arrays["roles"][role_i]
    contribs = []
    for kat in KATY:
        v = arrays[kat][index]
        cos = float(cosine(v.reshape(1, -1), role_vec).ravel()[0])
        conf = float(arrays[f"conf_{kat}"][index])
        evid = [
            {"cecha": f["name"], "value": f["value"], "confidence": f["confidence"], "evidence": f["evidence"][:120]}
            for f in cand["cechy"] if f["kat"] == kat and f["value"] is not None
        ][:3]
        contribs.append({
            "kategoria": kat,
            "cosine": round(cos, 4),
            "confidence": round(conf, 4),
            "contribution": round(cos * max(conf, 0.05), 4),
            "evidence": evid,
        })
    contribs.sort(key=lambda x: x["contribution"], reverse=True)
    return contribs


def shap_values(ranker, candidates, arrays, role: str, index: int) -> list[dict]:
    import shap
    role_i = arrays["role_names"].index(role)
    X = features(candidates, role, arrays, role_i)
    explainer = shap.TreeExplainer(ranker.model)
    values = np.asarray(explainer.shap_values(X))
    if values.ndim == 3:
        values = values[0]
    row = values[index]
    out = [
        {"cecha": FEATURE_NAMES[j], "shap": round(float(row[j]), 4), "wartosc": round(float(X[index, j]), 4)}
        for j in range(len(FEATURE_NAMES))
    ]
    out.sort(key=lambda x: abs(x["shap"]), reverse=True)
    return out


def explain_at(cand: dict, role: str, arrays: dict, index: int, ranker=None, candidates=None) -> dict:
    payload = {
        "id": cand["id"],
        "rola": role,
        "flagi": cand["flagi"],
        "category_contributions": category_contributions(cand, role, arrays, index),
        "shap": [],
    }
    if ranker is not None and candidates is not None:
        try:
            payload["shap"] = shap_values(ranker, candidates, arrays, role, index)
        except Exception as exc:
            payload["shap_error"] = str(exc)
    return payload
