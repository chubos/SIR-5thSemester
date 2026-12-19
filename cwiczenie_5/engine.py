"""Warstwa UI nad silnikiem cwiczenia 4. Indeks z dysku, bez pelnego rebuildu."""

from __future__ import annotations

import sqlite3
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / ".pydeps"))
sys.path.insert(0, str(ROOT / "cwiczenie_4"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from api import RecommendationAPI
from embed import (
    INDEX_DIR,
    KATY,
    ROLE_TEXTS,
    _kat_items,
    behavior_items,
    competence_items,
    cosine,
    save_index,
    weighted_vector,
)
from explain import category_contributions
from load import db_path, get, load_candidates
from rank import FEATURE_NAMES, Ranker, features
from team import optimize_team

KAT_LABELS = {
    "dane_podstawowe": "Dane podstawowe",
    "wyksztalcenie": "Wyksztalcenie",
    "kompetencje": "Kompetencje",
    "dyspozycyjnosc": "Dyspozycyjnosc",
    "osobowosc": "Osobowosc",
    "zdrowie": "Zdrowie",
    "doswiadczenie": "Doswiadczenie",
}


def show(value) -> str:
    if value is None or value == "":
        return "brak danych"
    if isinstance(value, bool):
        return "tak" if value else "nie"
    return str(value)


def _contacts() -> dict[str, dict]:
    conn = sqlite3.connect(db_path())
    conn.row_factory = sqlite3.Row
    out = {
        row["id"]: {"email": row["email"], "telefon": row["telefon"], "miasto": row["miasto"]}
        for row in conn.execute("SELECT id, email, telefon, miasto FROM kandydaci")
    }
    conn.close()
    return out


def _attach_contacts(candidates: list[dict]) -> list[dict]:
    extra = _contacts()
    for cand in candidates:
        info = extra.get(cand["id"], {})
        cand["email"] = info.get("email")
        cand["telefon"] = info.get("telefon")
        cand["miasto"] = info.get("miasto")
    return candidates


def _must_have_fail(cand: dict, must_have: dict) -> list[str]:
    reasons = []
    if must_have.get("ros2"):
        ros = get(cand, "framework_ros2")
        if ros is None or float(ros) < 4:
            reasons.append("filtr: ROS 2 < 4")
    if must_have.get("sep"):
        if get(cand, "uprawnienia_sep") is not True:
            reasons.append("filtr: brak SEP")
    if must_have.get("prawo_jazdy_b"):
        if get(cand, "prawo_jazdy_b") is not True:
            reasons.append("filtr: brak prawa jazdy B")
    return reasons


def _category_score(index: int, role_index: int, arrays: dict, weights: dict) -> float:
    role_vec = arrays["roles"][role_index]
    acc = wsum = 0.0
    for kat in KATY:
        w = float(weights.get(kat, 1.0))
        wsum += w
        v = arrays[kat][index]
        cos = float(cosine(v.reshape(1, -1), role_vec).ravel()[0])
        if not np.isfinite(cos):
            cos = 0.0
        conf = float(arrays[f"conf_{kat}"][index])
        acc += w * cos * max(conf, 0.05)
    return acc / wsum if wsum else 0.0


def _refresh_vectors(candidates: list[dict], arrays: dict, ids: list[str]) -> dict:
    by_id = {c["id"]: c for c in candidates}
    pos = {cid: i for i, cid in enumerate(arrays["ids"])}
    for cid in ids:
        cand = by_id.get(cid)
        if cand is None or cid not in pos:
            continue
        i = pos[cid]
        for kat in KATY:
            texts, confs = _kat_items(cand, kat)
            vec, mean_c = weighted_vector(texts, confs)
            arrays[kat][i] = vec
            arrays[f"conf_{kat}"][i] = mean_c
        ct, cc = competence_items(cand)
        arrays["competence"][i] = weighted_vector(ct, cc)[0]
        bt, bc = behavior_items(cand)
        bvec, _ = weighted_vector(bt, bc)
        sents = [float(op.get("sentiment") or 0) for op in cand["opinie"]]
        if sents and (sum(sents) / len(sents)) < 0:
            bvec = bvec * max(0.15, 1.0 + sum(sents) / len(sents))
        arrays["behavior"][i] = bvec
    save_index(arrays)
    return arrays


class Engine:
    def __init__(self):
        if not (INDEX_DIR / "wektory.npz").exists():
            raise FileNotFoundError("Brak indeksu cwiczenie_4/index/wektory.npz — najpierw uruchom cwiczenie_4/run.py")
        self.base = RecommendationAPI(rebuild=False)
        self.candidates = _attach_contacts(self.base.candidates)
        self.base.candidates = self.candidates
        self.arrays = self.base.arrays
        self.ranker = self.base.ranker
        self.category_weights = None
        self.must_have = None
        self.rerank()

    def rerank(self, category_weights=None, must_have=None):
        self.category_weights = category_weights
        self.must_have = must_have or {}
        weights = {kat: 1.0 for kat in KATY}
        if category_weights:
            weights.update({k: float(v) for k, v in category_weights.items() if k in weights})
        use_weights = any(abs(weights[k] - 1.0) > 1e-9 for k in KATY)
        self.by_id = {c["id"]: i for i, c in enumerate(self.candidates)}
        self.full = {}
        self.view = {}
        filter_on = any(self.must_have.values())
        for role in ROLE_TEXTS:
            rows = self.ranker.rank_role(role, self.candidates, self.arrays, k=len(self.candidates))
            role_i = self.arrays["role_names"].index(role)
            scored = []
            team_rows = []
            for row in rows:
                cand = self.candidates[self.by_id[row["id"]]]
                score = float(row["score"])
                if use_weights:
                    score += 3.0 * _category_score(self.by_id[row["id"]], role_i, self.arrays, weights)
                fail = _must_have_fail(cand, self.must_have)
                base = {
                    **row,
                    "miasto": cand.get("miasto"),
                    "score": round(score, 4),
                }
                team_rows.append(base)
                allowed = bool(row["allowed"]) and not fail
                reasons = list(row["guardrail_reasons"]) + fail
                scored.append({
                    **base,
                    "allowed": allowed,
                    "guardrail_reasons": reasons,
                })
            scored.sort(key=lambda r: r["score"], reverse=True)
            team_rows.sort(key=lambda r: r["score"], reverse=True)
            self.full[role] = team_rows
            self.view[role] = [
                r for r in scored
                if not (filter_on and any(x.startswith("filtr:") for x in r["guardrail_reasons"]))
            ]
        return self.view

    def rank_role(self, role: str, k: int = 10) -> dict:
        rows = self.view[role][:k]
        return {"role": role, "k": k, "candidates": rows}

    def optimize_team(self, pinned=None, excluded=None) -> dict:
        return optimize_team(self.full, self.candidates, pinned=pinned, excluded=excluded)

    def explain(self, candidate_id: str, role: str) -> dict:
        i = self.by_id[candidate_id]
        cand = self.candidates[i]
        payload = {
            "id": cand["id"],
            "rola": role,
            "flagi": cand["flagi"],
            "category_contributions": category_contributions(cand, role, self.arrays, i),
            "shap": [],
            "shap_baseline": 0.0,
        }
        try:
            import shap
            role_i = self.arrays["role_names"].index(role)
            X = features(self.candidates, role, self.arrays, role_i)
            explainer = shap.TreeExplainer(self.ranker.model)
            values = np.asarray(explainer.shap_values(X))
            if values.ndim == 3:
                values = values[0]
            row = values[i]
            base = explainer.expected_value
            if isinstance(base, (list, tuple, np.ndarray)):
                base = float(np.asarray(base).ravel()[0])
            out = [
                {"cecha": FEATURE_NAMES[j], "shap": round(float(row[j]), 4), "wartosc": round(float(X[i, j]), 4)}
                for j in range(len(FEATURE_NAMES))
            ]
            out.sort(key=lambda x: abs(x["shap"]), reverse=True)
            payload["shap"] = out
            payload["shap_baseline"] = round(float(base), 4)
        except Exception as exc:
            payload["shap_error"] = str(exc)
        return payload

    def candidate(self, candidate_id: str) -> dict:
        return self.candidates[self.by_id[candidate_id]]

    def refresh_after_hitl(self, ids: list[str]):
        self.candidates = _attach_contacts(load_candidates())
        self.arrays = _refresh_vectors(self.candidates, self.arrays, ids)
        self.ranker = Ranker().fit(self.candidates, self.arrays)
        self.base.candidates = self.candidates
        self.base.arrays = self.arrays
        self.base.ranker = self.ranker
        self.rerank(self.category_weights, self.must_have)


def load_api() -> Engine:
    return Engine()


def candidate_label(api: Engine, cid: str) -> str:
    c = api.candidate(cid)
    return f"{c['id']} | {c['imie']} {c['nazwisko']}"


def profile_rows(cand: dict) -> list[dict]:
    rows = []
    for rec in cand["cechy"]:
        rows.append({
            "kategoria": KAT_LABELS.get(rec["kat"], rec["kat"]),
            "cecha": rec["name"],
            "wartosc": show(rec["value"]),
            "confidence": round(float(rec["confidence"] or 0), 2),
            "evidence": rec["evidence"] or "brak danych",
        })
    return rows


def opinion_summary(cand: dict) -> dict:
    ops = cand.get("opinie") or []
    if not ops:
        return {"n": 0, "sredni_sentyment": None, "negatywne": 0}
    sents = [float(o.get("sentiment") or 0) for o in ops]
    return {
        "n": len(ops),
        "sredni_sentyment": round(sum(sents) / len(sents), 3),
        "negatywne": sum(1 for o in ops if o.get("kind") == "negative"),
    }


def basic_attrs(cand: dict) -> dict:
    return {
        "id": cand["id"],
        "imie": show(cand.get("imie")),
        "nazwisko": show(cand.get("nazwisko")),
        "rola": show(cand.get("rola")),
        "miasto": show(cand.get("miasto")),
        "email": show(cand.get("email")),
        "telefon": show(cand.get("telefon")),
        "ROS2": show(get(cand, "framework_ros2")),
        "C++": show(get(cand, "znajomosc_cpp")),
        "prawo_jazdy_B": show(get(cand, "prawo_jazdy_b")),
    }
