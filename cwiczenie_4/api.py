"""Czyste API JSON dla przyszlego UI: ranking roli, zespol, uzasadnienie."""

from __future__ import annotations

from embed import ROLE_TEXTS, build_vectors, load_index
from explain import explain_at
from load import load_candidates
from rank import Ranker
from team import optimize_team


class RecommendationAPI:
    def __init__(self, rebuild: bool = True):
        self.candidates = load_candidates()
        if rebuild:
            self.arrays = build_vectors(self.candidates)
        else:
            self.arrays = load_index()
        self.ranker = Ranker().fit(self.candidates, self.arrays)
        self.full = {role: self.ranker.rank_role(role, self.candidates, self.arrays, k=len(self.candidates)) for role in ROLE_TEXTS}
        self.by_id = {c["id"]: i for i, c in enumerate(self.candidates)}

    def rank_role(self, role: str, k: int = 10) -> dict:
        rows = self.full[role][:k]
        return {"role": role, "k": k, "candidates": rows}

    def optimize_team(self) -> dict:
        return optimize_team(self.full, self.candidates)

    def explain(self, candidate_id: str, role: str) -> dict:
        i = self.by_id[candidate_id]
        return explain_at(self.candidates[i], role, self.arrays, i, self.ranker, self.candidates)

    def run(self) -> dict:
        top = {role: self.rank_role(role, 10)["candidates"] for role in ROLE_TEXTS}
        team = self.optimize_team()
        explanations = [self.explain(m["id"], m["assigned_role"]) for m in team["team"]]
        return {
            "meta": {
                "n_candidates": len(self.candidates),
                "embedding": "sentence-transformers paraphrase-multilingual-MiniLM-L12-v2, waga confidence",
                "index": "scipy/numpy macierze w cwiczenie_4/index/wektory.npz",
                "ranker": self.ranker.backend,
                "team_optimizer": "scipy.optimize.milp",
                "explanations": "SHAP + dekompozycja wag 7 kategorii",
            },
            "rankings": top,
            "team": team,
            "team_explanations": explanations,
        }
