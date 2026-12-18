"""Nyaya Triage - Streamlit interface.   Run:  streamlit run app.py"""
import json

import numpy as np
import pandas as pd
import streamlit as st

from nyaya.engine import MODEL_DIR, DATA_DIR, NyayaEngine, load_cases
from nyaya.knowledge_base import CATEGORIES
from nyaya.survival import km_median
from nyaya.synth_data import STATES, TIERS, VALUE_BANDS

st.set_page_config(page_title="Nyaya Triage", page_icon="⚖️", layout="wide")


@st.cache_resource(show_spinner="Training models on first run (a few seconds)...")
def get_engine():
    return NyayaEngine.load_or_train()


@st.cache_data
def get_cases():
    return load_cases()


engine = get_engine()
cat_ids = list(CATEGORIES.keys())
label_of = {c: CATEGORIES[c]["label"] for c in cat_ids}

# ------------------------------------------------------------------ sidebar
with st.sidebar:
    st.title("⚖️ Nyaya Triage")
    st.caption("Legal information and case-delay forecasts in plain language")
    state = st.selectbox("Your state", STATES, index=0)
    tier = st.selectbox("Forum level", TIERS)
    value = st.selectbox("Claim value", VALUE_BANDS, index=1)
    use_llm = st.checkbox("Simplify answer with an LLM (needs ANTHROPIC_API_KEY)", value=False)
    st.warning("Demo build: court-duration data is SYNTHETIC. Forecasts are illustrative until "
               "retrained on real NJDG / eCourts data.")
    st.caption("Not legal advice. Free legal aid: NALSA 15100.")

tab_ask, tab_est, tab_dash, tab_q, tab_about = st.tabs(
    ["💬 Ask", "⏱️ Delay estimator", "📊 Dashboard", "🧪 Model quality", "ℹ️ About"])

# ------------------------------------------------------------------ ASK
EXAMPLES = [
    "My landlord is not returning my security deposit",
    "मेरा चेक बाउंस हो गया और पैसे नहीं मिले",
    "police meri FIR likhne se mana kar rahi hai",
    "Someone called pretending to be my bank and money left my UPI",
]
with tab_ask:
    st.subheader("Describe your problem in English, Hindi or Hinglish")
    cols = st.columns(len(EXAMPLES))
    for i, ex in enumerate(EXAMPLES):
        if cols[i].button(ex[:38] + ("…" if len(ex) > 38 else ""), key=f"ex{i}"):
            st.session_state["q"] = ex
    query = st.text_area("Your problem", key="q", height=110,
                         placeholder="e.g. My employer has not paid my salary for 3 months")
    go = st.button("Get guidance", type="primary")

    if go and query.strip():
        top_ans = engine.answer(query, state, tier, value)
        override = None
        if not top_ans["confident"]:
            st.info("I am not fully sure what this is about. Please pick the closest topic or add detail.")
            alts = [c for c in cat_ids]
            override = st.selectbox("Closest topic", alts, format_func=lambda c: label_of[c])
        ans = engine.answer(query, state, tier, value, category_override=override) if override else top_ans
        info, d = ans["info"], ans["delay"]

        if ans["urgent"]:
            st.error("If you are in danger or money is being lost right now, act immediately: "
                     + "; ".join(info["helplines"]))

        c1, c2, c3 = st.columns(3)
        c1.metric("Likely issue", ans["category_label"])
        c2.metric("Confidence", f"{ans['alternatives'][0][1]:.0%}")
        c3.metric("Typical time to resolve", f"{d['median_months']:.0f} months")

        with st.expander("Other possibilities considered"):
            for lab, p in ans["alternatives"]:
                st.write(f"{lab}: {p:.0%}")
                st.progress(min(max(p, 0.0), 1.0))

        st.markdown(f"**What this means.** {info['overview']}")
        st.markdown("**Relevant law:** " + "; ".join(info["laws"]))
        st.markdown("**Where to go:** " + info["forum"])
        st.markdown("### What to do next")
        for n, s in enumerate(info["steps"], 1):
            st.markdown(f"{n}. {s}")
        a, b = st.columns(2)
        with a:
            st.markdown("**Documents to collect**")
            for x in info["documents"]:
                st.markdown(f"- {x}")
        with b:
            st.markdown("**Time limit**")
            st.write(info["time_limit"])
            st.markdown("**Cheaper / faster routes**")
            for x in info["cheaper_routes"]:
                st.markdown(f"- {x}")

        st.markdown("### How long might this take? (demo model)")
        curve = pd.DataFrame({"Months since filing": d["times"],
                              "Chance resolved": 1 - d["survival"]}).set_index("Months since filing")
        st.line_chart(curve)
        r = d["resolved_within"]
        st.caption(f"For similar cases in {state}: about {r[12]:.0%} resolved within 1 year, "
                   f"{r[36]:.0%} within 3 years, {r[60]:.0%} within 5 years. "
                   f"Half are resolved by ~{d['median_months']:.0f} months; 90% by ~{d['p90_months']:.0f}.")

        with st.expander("Free legal aid"):
            st.write(ans["legal_aid"]["text"])
        with st.expander("Sources used (retrieved passages)"):
            for p in ans["passages"]:
                st.markdown(f"**{p['kind']}** (match {p['score']:.2f}): {p['text']}")
                st.caption("Basis: " + p["cite"])
        if use_llm:
            with st.spinner("Simplifying..."):
                txt = engine.llm_rewrite(ans)
            if txt:
                st.markdown("### Simplified explanation")
                st.write(txt)
            else:
                st.info("Set the ANTHROPIC_API_KEY environment variable to enable this.")
        st.caption(ans["disclaimer"])

# ------------------------------------------------------------------ ESTIMATOR
with tab_est:
    st.subheader("Compare expected case duration")
    ct = st.selectbox("Case type", cat_ids, format_func=lambda c: label_of[c], key="est_ct")
    sel_states = st.multiselect("States to compare", STATES, default=STATES[:3])
    if sel_states:
        series = {}
        rows = []
        for s in sel_states:
            f = engine.survival.forecast(ct, s, tier, value)
            series[s] = 1 - f["survival"]
            rows.append({"State": s, "Median (months)": round(f["median_months"], 1),
                         "75% resolved by": round(f["p75_months"], 1),
                         "90% resolved by": round(f["p90_months"], 1)})
        st.line_chart(pd.DataFrame(series, index=f["times"]))
        st.dataframe(pd.DataFrame(rows), hide_index=True)
    st.caption("Weibull accelerated-failure-time model trained with right-censoring. Demo data is synthetic.")

# ------------------------------------------------------------------ DASHBOARD
with tab_dash:
    st.subheader("Pendency and duration analytics (synthetic demo data)")
    cases = get_cases()
    g = cases.groupby("case_type")
    summary = pd.DataFrame({
        "Median months (Kaplan-Meier)": g.apply(lambda x: km_median(x["duration_months"].values,
                                                                      x["resolved"].values)),
        "% still pending": g["resolved"].apply(lambda x: 100 * (1 - x.mean())),
        "Cases": g.size(),
    })
    summary.index = [label_of[c] for c in summary.index]
    a, b = st.columns(2)
    a.markdown("**Median time to resolution by case type**")
    a.bar_chart(summary["Median months (Kaplan-Meier)"])
    b.markdown("**Share of cases still pending**")
    b.bar_chart(summary["% still pending"])
    st.markdown("**Average expected median duration by state (selected case type)**")
    ct2 = st.selectbox("Case type", cat_ids, format_func=lambda c: label_of[c], key="dash_ct")
    st_df = pd.DataFrame({"State": STATES,
                          "Median months": [engine.survival.forecast(ct2, s, tier, value)["median_months"]
                                            for s in STATES]}).set_index("State")
    st.bar_chart(st_df)
    st.dataframe(summary.round(1))

# ------------------------------------------------------------------ MODEL QUALITY
with tab_q:
    st.subheader("How good are the models?")
    mpath = MODEL_DIR / "metrics.json"
    if mpath.exists():
        m = json.loads(mpath.read_text())
        c1, c2, c3 = st.columns(3)
        c1.metric("Classifier accuracy (held-out hand-written queries)",
                  f"{m['classifier_handwritten']['accuracy']:.0%}")
        c2.metric("Classifier accuracy (synthetic split, optimistic)",
                  f"{m['classifier_synthetic_split']['accuracy']:.0%}")
        c3.metric("Survival C-index (test)", f"{m['survival']['c_index_test']:.2f}")
        st.caption("The synthetic-split score is inflated because test queries come from the same templates; "
                   "the hand-written set is the honest number. C-index: 0.5 = random, 1.0 = perfect ordering.")
        cal = pd.read_csv(DATA_DIR / "calibration.csv")
        cal["case_type"] = cal["case_type"].map(label_of)
        st.markdown("**Calibration: model vs Kaplan-Meier median (months)**")
        st.dataframe(cal.round(1), hide_index=True)
    else:
        st.info("Run `python train.py` to generate metrics.")

# ------------------------------------------------------------------ ABOUT
with tab_about:
    st.subheader("About Nyaya Triage")
    st.markdown("""
**Pipeline:** query → multilingual classifier → grounded retrieval from a curated legal knowledge base →
step-by-step guidance + survival-model forecast of how long similar cases take + free legal-aid routing.

**ML components:** char n-gram TF-IDF + logistic regression (multilingual intent), TF-IDF passage retrieval
(RAG-style grounding), Weibull AFT survival model with censoring (written from scratch, analytic gradients).

**Limitations:** gives legal information, not advice; knowledge base must be reviewed by a lawyer;
duration forecasts are only as good as the training data (synthetic here).
    """)

# ------------------------------------------------------------------ FOOTER
st.divider()
f1, f2, f3 = st.columns([2.2, 0.7, 3])
with f1:
    st.markdown("<div style='text-align:right; padding-top:0.45rem;'>"
                "This site is built by <b>Saurabh Bhaskar</b> and</div>", unsafe_allow_html=True)
with f2:
    with st.popover("Team"):
        st.markdown("**Team members**")
        for member in ["Himanshu Kumar", "Mithun Kumar", "Sumit Raj", "Shivam Kumar"]:
            st.markdown(f"- {member}")
