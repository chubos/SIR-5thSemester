"""Dashboard rekrutera: ranking LTR, karta XAI, zespol What-If, HITL."""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / ".pydeps"))
sys.path.insert(0, str(ROOT / "cwiczenie_4"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from embed import KATY, ROLE_TEXTS
from engine import KAT_LABELS, basic_attrs, candidate_label, load_api, opinion_summary, profile_rows, show
from hitl import list_low_confidence, save_feature
from team_ui import coverage_matrix, coverage_summary

st.set_page_config(page_title="SIR — rekrutacja", layout="wide")


@st.cache_resource
def api_cached():
    return load_api()


def shap_chart(shap_rows: list[dict], baseline: float):
    labels = [r["cecha"] for r in shap_rows][::-1]
    values = [r["shap"] for r in shap_rows][::-1]
    colors = ["#2e7d32" if v >= 0 else "#c62828" for v in values]
    fig = go.Figure(go.Bar(x=values, y=labels, orientation="h", marker_color=colors))
    fig.add_vline(x=0, line_dash="dash", line_color="#666")
    fig.update_layout(
        title=f"SHAP wzgledem wartosci bazowej {baseline:.3f}",
        xaxis_title="wplyw na score",
        height=360,
        margin=dict(l=20, r=20, t=50, b=20),
    )
    return fig


def ensure_rank(api, weights, must_have):
    key = (tuple(sorted(weights.items())), tuple(sorted(must_have.items())))
    if st.session_state.get("rank_key") != key:
        api.rerank(category_weights=weights, must_have=must_have)
        st.session_state["rank_key"] = key


api = api_cached()
if "weights" not in st.session_state:
    st.session_state["weights"] = {k: 1.0 for k in KATY}
if "pinned" not in st.session_state:
    st.session_state["pinned"] = {}
if "excluded" not in st.session_state:
    st.session_state["excluded"] = []

st.title("System inteligentnej rekomendacji")
st.caption("Silnik Learning-to-Rank, optymalizacja zespolu 6 osob, baza SQLite.")

view = st.sidebar.radio("Widok", ["Ranking", "Karta kandydata", "Zespol What-If", "HITL"])
role = st.sidebar.selectbox("Rola", list(ROLE_TEXTS))
k = st.sidebar.slider("Top-K", 3, 30, 10)

st.sidebar.markdown("**Wagi 7 kategorii**")
weights = {}
for kat in KATY:
    weights[kat] = st.sidebar.slider(KAT_LABELS[kat], 0.0, 2.0, float(st.session_state["weights"].get(kat, 1.0)), 0.1, key=f"w_{kat}")
st.session_state["weights"] = weights

st.sidebar.markdown("**Filtry must-have**")
must_have = {
    "ros2": st.sidebar.checkbox("ROS 2 >= 4"),
    "sep": st.sidebar.checkbox("Uprawnienia SEP"),
    "prawo_jazdy_b": st.sidebar.checkbox("Prawo jazdy kat. B"),
}
ensure_rank(api, weights, must_have)

if view == "Ranking":
    st.subheader(f"Top-{k}: {role}")
    rows = api.rank_role(role, k)["candidates"]
    table = []
    for r in rows:
        table.append({
            "id": r["id"],
            "kandydat": f"{r['imie']} {r['nazwisko']}",
            "score": r["score"],
            "aplikowana rola": r["aplikowana_rola"],
            "miasto": show(r.get("miasto")),
            "guardrails": "OK" if r["allowed"] else "ALERT",
            "powody": "; ".join(r["guardrail_reasons"]) if r["guardrail_reasons"] else "brak danych",
        })
    st.dataframe(pd.DataFrame(table), use_container_width=True, hide_index=True)
    alerts = [r for r in rows if r["guardrail_reasons"]]
    if alerts:
        st.warning("Alerty Guardrails: " + " | ".join(
            f"{a['imie']} {a['nazwisko']}: {', '.join(a['guardrail_reasons'])}" for a in alerts[:8]
        ))
    pick = st.selectbox("Otworz karte", [r["id"] for r in rows], format_func=lambda cid: candidate_label(api, cid))
    st.session_state["selected"] = pick

elif view == "Karta kandydata":
    ids = [c["id"] for c in api.candidates]
    default = st.session_state.get("selected", ids[0])
    cid = st.selectbox("Kandydat", ids, index=ids.index(default) if default in ids else 0, format_func=lambda x: candidate_label(api, x))
    cand = api.candidate(cid)
    expl = api.explain(cid, role)
    left, right = st.columns(2)
    with left:
        st.subheader(f"{cand['imie']} {cand['nazwisko']}")
        st.json(basic_attrs(cand))
        op = opinion_summary(cand)
        st.markdown(
            f"Opinie: {op['n']}, sredni sentyment: {show(op['sredni_sentyment'])}, negatywne: {op['negatywne']}"
        )
        if cand["flagi"]:
            st.error("Flagi: " + "; ".join(f"{f.get('cecha')}: {f.get('opis')}" for f in cand["flagi"]))
        cat_df = pd.DataFrame(expl["category_contributions"])
        st.bar_chart(cat_df.set_index("kategoria")["contribution"])
    with right:
        st.plotly_chart(shap_chart(expl["shap"], expl.get("shap_baseline", 0.0)), use_container_width=True)
        up = [s for s in expl["shap"] if s["shap"] > 0]
        down = [s for s in expl["shap"] if s["shap"] < 0]
        st.markdown("**Podnosza ocene:** " + (", ".join(s["cecha"] for s in up) or "brak danych"))
        st.markdown("**Obnizaja ocene:** " + (", ".join(s["cecha"] for s in down) or "brak danych"))
    st.subheader("Cechy, confidence i evidence")
    st.dataframe(pd.DataFrame(profile_rows(cand)), use_container_width=True, hide_index=True)

elif view == "Zespol What-If":
    st.subheader("Optymalny zespol 6 osob")
    cols = st.columns(3)
    pin_role = cols[0].selectbox("Przypnij do roli", ["(brak)"] + list(ROLE_TEXTS))
    pin_id = cols[1].selectbox("Kandydat do przypiecia", ["(brak)"] + [c["id"] for c in api.candidates], format_func=lambda x: x if x == "(brak)" else candidate_label(api, x))
    excl = cols[2].multiselect("Wyklucz", [c["id"] for c in api.candidates], default=st.session_state["excluded"], format_func=lambda x: candidate_label(api, x))
    if st.button("Przelicz zespol"):
        pinned = {}
        if pin_role != "(brak)" and pin_id != "(brak)":
            pinned[pin_role] = pin_id
        st.session_state["pinned"] = pinned
        st.session_state["excluded"] = excl
    team = api.optimize_team(pinned=st.session_state["pinned"], excluded=st.session_state["excluded"])
    if team.get("error"):
        st.error(team["error"])
    else:
        st.success(f"Suma score: {team['total_score']}")
        st.dataframe(pd.DataFrame([
            {
                "rola": m["assigned_role"],
                "id": m["id"],
                "kandydat": f"{m['imie']} {m['nazwisko']}",
                "score": m["score"],
                "przypiety": "tak" if m.get("pinned") else "nie",
                "guardrails": "; ".join(m.get("guardrail_reasons") or []) or "brak danych",
            }
            for m in team["team"]
        ]), use_container_width=True, hide_index=True)
        matrix = coverage_matrix(team["team"], api.candidates)
        st.subheader("Macierz pokrycia obszarow")
        shown = []
        for row in matrix:
            shown.append({k: ("tak" if v is True else "nie" if v is False else v) for k, v in row.items()})
        st.dataframe(pd.DataFrame(shown), use_container_width=True, hide_index=True)
        summary = coverage_summary(matrix)
        missing = [a for a, ok in summary.items() if not ok]
        if missing:
            st.warning("Brak pokrycia: " + ", ".join(missing))
        else:
            st.info("Wszystkie kluczowe obszary sa pokryte.")

else:
    st.subheader("Human-in-the-Loop: confidence < 0.7")
    rows = list_low_confidence(400)
    if not rows:
        st.info("Brak cech z confidence ponizej 0.7.")
    else:
        labels = [f"{r['id']} | {r['path']} | conf={r['confidence']:.2f}" for r in rows]
        choice = st.selectbox("Rekord", list(range(len(rows))), format_func=lambda i: labels[i])
        rec = rows[choice]
        st.write(f"{rec['imie']} {rec['nazwisko']} — {rec['kat']}")
        st.write("Evidence:", rec["evidence"] or "brak danych")
        with st.form("hitl_edit"):
            new_val = st.text_input("Wartosc", value="" if rec["value"] is None else str(rec["value"]))
            new_ev = st.text_area("Evidence", value=rec["evidence"] or "")
            c1, c2 = st.columns(2)
            do_approve = c1.form_submit_button("Zatwierdz")
            do_save = c2.form_submit_button("Zapisz korekte")
        if do_approve:
            save_feature(rec["id"], rec["path"], new_val or str(rec["value"]), True, new_ev)
            api.refresh_after_hitl([rec["id"]])
            st.session_state["rank_key"] = None
            st.success("Zapisano zatwierdzenie w SQLite.")
            st.rerun()
        if do_save:
            save_feature(rec["id"], rec["path"], new_val, False, new_ev)
            api.refresh_after_hitl([rec["id"]])
            st.session_state["rank_key"] = None
            st.success("Zapisano korekte w SQLite.")
            st.rerun()
