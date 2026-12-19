"""Osadzenia sentence-transformers dla 7 kategorii, wazenie confidence, indeks macierzy SciPy."""

from __future__ import annotations

from pathlib import Path

import numpy as np
from scipy.spatial.distance import cdist

KATY = [
    "dane_podstawowe", "wyksztalcenie", "kompetencje",
    "dyspozycyjnosc", "osobowosc", "zdrowie", "doswiadczenie",
]

ROLE_TEXTS = {
    "In\u017cynier ROS": "Inzynier ROS. C++ ROS 2 SLAM Python Gazebo Linux lokalizacja Nav2.",
    "Konstruktor Mechanik": "Konstruktor Mechanik CAD SolidWorks MES obudowy sensory.",
    "In\u017cynier Safety / ISO 26262": "Inzynier Safety ISO 26262 HARA ASIL safety case automotive.",
    "In\u017cynier Integracji i Test\u00f3w Poligonowych": "Testy poligonowe prawo jazdy teren telemetria logi kampanie.",
    "Architekt Systemowy Autonomii": "Architekt autonomii przeplyw danych stan misji V2X C++ ROS 2.",
    "In\u017cynier System\u00f3w Wbudowanych": "Embedded C++ STM32 CAN-FD PCB Altium RTOS firmware.",
}

MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
INDEX_DIR = Path(__file__).resolve().parent / "index"
_MODEL = None


def model():
    global _MODEL
    if _MODEL is None:
        from sentence_transformers import SentenceTransformer
        _MODEL = SentenceTransformer(MODEL_NAME)
    return _MODEL


def triple_text(cecha: dict) -> str:
    chunk = f"{cecha['name']}: {cecha['value']}"
    if cecha.get("evidence"):
        chunk += f". {cecha['evidence'][:160]}"
    return chunk


def encode(texts: list[str]) -> np.ndarray:
    if not texts:
        return np.zeros((0, 384), dtype=np.float32)
    vecs = model().encode(texts, normalize_embeddings=True, show_progress_bar=False, batch_size=32)
    return np.asarray(vecs, dtype=np.float32)


def weighted_vector(texts: list[str], confs: list[float]) -> tuple[np.ndarray, float]:
    if not texts:
        return np.zeros(384, dtype=np.float32), 0.0
    V = encode(texts)
    w = np.asarray([max(float(c), 0.0) for c in confs], dtype=np.float32)
    if float(w.sum()) <= 1e-9:
        w = np.ones_like(w) / max(len(w), 1)
    else:
        w = w / w.sum()
    v = (V * w[:, None]).sum(axis=0)
    n = float(np.linalg.norm(v) + 1e-9)
    mean_c = float(np.mean(confs)) if confs else 0.0
    return (v / n) * mean_c, mean_c  # niepewne cechy maja mniejszy wklad


def cosine(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    if a.ndim == 1:
        a = a.reshape(1, -1)
    if b.ndim == 1:
        b = b.reshape(1, -1)
    return 1.0 - cdist(a, b, metric="cosine")


def _kat_items(cand: dict, kat: str) -> tuple[list[str], list[float]]:
    texts, confs = [], []
    for c in cand["cechy"]:
        if c["kat"] != kat or c["value"] is None:
            continue
        texts.append(triple_text(c))
        confs.append(float(c["confidence"] or 0))
    return texts, confs


def competence_items(cand: dict) -> tuple[list[str], list[float]]:
    texts, confs = [], []
    for kat in ("wyksztalcenie", "kompetencje", "doswiadczenie"):
        t, c = _kat_items(cand, kat)
        texts.extend(t)
        confs.extend(c)
    return texts, confs


def behavior_items(cand: dict) -> tuple[list[str], list[float]]:
    texts, confs = [], []
    for op in cand["opinie"]:
        sent = float(op.get("sentiment") or 0)
        evid = (op.get("evidence") or "")[:200]
        texts.append(f"[{op['kind']}] {evid}")
        # opinia krytyczna obniza kanal behawioralny
        confs.append(max(0.05, 0.8 + min(0.0, sent)))
    t, c = _kat_items(cand, "osobowosc")
    texts.extend(t)
    confs.extend(c)
    return texts, confs


def build_vectors(candidates: list[dict]) -> dict:
    n = len(candidates)
    arrays = {k: np.zeros((n, 384), dtype=np.float32) for k in KATY}
    arrays.update({f"conf_{k}": np.zeros(n, dtype=np.float32) for k in KATY})
    arrays["competence"] = np.zeros((n, 384), dtype=np.float32)
    arrays["behavior"] = np.zeros((n, 384), dtype=np.float32)

    for i, cand in enumerate(candidates):
        for kat in KATY:
            texts, confs = _kat_items(cand, kat)
            vec, mean_c = weighted_vector(texts, confs)
            arrays[kat][i] = vec
            arrays[f"conf_{kat}"][i] = mean_c
        ct, cc = competence_items(cand)
        arrays["competence"][i] = weighted_vector(ct, cc)[0]
        bt, bc = behavior_items(cand)
        bvec, _ = weighted_vector(bt, bc)
        # jesli sredni sentyment opinii jest ujemny, oslab wektor
        sents = [float(op.get("sentiment") or 0) for op in cand["opinie"]]
        if sents and (sum(sents) / len(sents)) < 0:
            bvec = bvec * max(0.15, 1.0 + sum(sents) / len(sents))
        arrays["behavior"][i] = bvec
        if (i + 1) % 50 == 0 or i + 1 == n:
            print(f"  embedding {i + 1}/{n}")

    roles = list(ROLE_TEXTS)
    arrays["roles"] = encode([ROLE_TEXTS[r] for r in roles])
    arrays["role_names"] = roles
    arrays["ids"] = [c["id"] for c in candidates]
    save_index(arrays)
    return arrays


def save_index(arrays: dict) -> Path:
    INDEX_DIR.mkdir(parents=True, exist_ok=True)
    payload = {k: v for k, v in arrays.items() if isinstance(v, np.ndarray)}
    payload["role_names"] = np.asarray(arrays["role_names"])
    payload["ids"] = np.asarray(arrays["ids"])
    path = INDEX_DIR / "wektory.npz"
    np.savez_compressed(path, **payload)
    return path


def load_index() -> dict:
    path = INDEX_DIR / "wektory.npz"
    data = np.load(path, allow_pickle=False)
    arrays = {k: data[k] for k in data.files}
    arrays["role_names"] = [str(x) for x in arrays["role_names"].tolist()]
    arrays["ids"] = [str(x) for x in arrays["ids"].tolist()]
    return arrays
