# Nyaya Triage

**AI legal-access assistant for India.** A person describes a legal problem in English, Hindi or Hinglish and gets:
what kind of problem it is, which law applies, step-by-step next actions, documents to collect, time limits,
cheaper routes (Lok Adalat, mediation, consumer helpline), free legal-aid contacts, and a **forecast of how long
similar cases take** using survival analysis.

> Legal information only, not legal advice. Court-duration data in this build is **synthetic** (see below).

## Quick start

```bash
python -m venv venv && source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python train.py            # optional; the app trains automatically on first run
streamlit run app.py       # opens the web interface
python cli.py "my landlord is not returning my deposit" Bihar    # no-UI version
python tests/test_core.py  # smoke tests
```

Optional LLM simplification: `export ANTHROPIC_API_KEY=...` then tick the checkbox in the sidebar.

## Architecture

```
 User query (EN / HI / Hinglish)
        │
        ▼
 ┌──────────────────┐   top-3 + confidence      ┌───────────────────────────┐
 │ Intent classifier│ ───────────────────────▶ │ Low confidence? ask user   │
 │ char n-gram TF-IDF│                          │ to pick the closest topic  │
 │ + Logistic Reg.  │                          └───────────────────────────┘
 └──────────────────┘
        │ category
        ▼
 ┌──────────────────┐     ┌────────────────────┐    ┌──────────────────────┐
 │ Retriever (RAG)  │     │ Knowledge base      │    │ Survival model        │
 │ TF-IDF cosine    │◀───▶│ 12 legal topics:    │    │ Weibull AFT with      │
 │ over passages    │     │ laws, steps, docs,  │    │ right-censoring       │
 └──────────────────┘     │ time limits, aid    │    │ features: case type,  │
        │                 └────────────────────┘    │ state, forum, value   │
        ▼                                            └──────────────────────┘
 ┌──────────────────────────────────────────────────────────────────────┐
 │ Answer builder: grounded guidance + citations + delay forecast +      │
 │ free-legal-aid routing + disclaimer  (optional LLM plain-language     │
 │ rewrite constrained to the retrieved text)                            │
 └──────────────────────────────────────────────────────────────────────┘
        │
        ▼
 Streamlit UI: Ask · Delay estimator · Dashboard · Model quality · About
```

## Project layout

| File | Purpose |
|---|---|
| `app.py` | Streamlit interface (5 tabs) |
| `train.py` | Generates data, trains and evaluates both models, writes `models/metrics.json` |
| `cli.py` | Command-line interface |
| `nyaya/knowledge_base.py` | 12 curated legal topics and legal-aid text (**have a lawyer review before real use**) |
| `nyaya/classifier.py` | Multilingual intent classifier |
| `nyaya/retriever.py` | Passage retrieval (RAG-style grounding) |
| `nyaya/survival.py` | Weibull AFT survival model (written from scratch with analytic gradients), Kaplan-Meier, C-index |
| `nyaya/engine.py` | Combines all components into one answer |
| `nyaya/synth_data.py` | Synthetic queries and synthetic court cases |
| `tests/` | Hand-written held-out queries and smoke tests |

## Results from the included run

| Model | Metric | Value |
|---|---|---|
| Intent classifier | Accuracy on 36 **hand-written unseen** queries (3 per topic, mixed languages) | **83%** (macro-F1 0.82) |
| Intent classifier | Accuracy on synthetic split | 100% (inflated: same templates; report the 83% instead) |
| Survival model | Concordance index (test) | **0.74** |
| Survival model | Median vs Kaplan-Meier (pooled, per case type) | within ~1-3 months for most types |
| Data | Share of cases still pending (censored) | 31% |

Why survival analysis: 31% of cases are still pending. Ordinary regression would treat them as finished and
underestimate duration; the censored likelihood uses them correctly.

## Using real data (do this for your final submission)

1. **Case durations.** Export case-level or aggregated data from NJDG (njdg.ecourts.gov.in) / eCourts, or
   the data.gov.in court datasets. Build `data/cases.csv` with columns:
   `case_type, state, forum_tier, claim_value, duration_months, resolved`
   (`resolved = 1` if disposed, `0` if still pending; `duration_months` = months from filing to disposal, or to the
   data snapshot date if pending). Map the real case types to the 12 topics (or extend `CATEGORIES`).
   Then in `train.py` replace `generate_cases()` with `pd.read_csv("data/cases.csv")` and re-run.
2. **Queries.** Replace or extend `generate_queries()` with real queries (e.g. labelled from legal-aid
   helpline logs, public Q&A forums, or your classmates' written scenarios). Add more held-out items to
   `tests/handwritten_queries.py` to make the evaluation stronger.
3. **Knowledge base.** Verify each entry in `nyaya/knowledge_base.py` against the official bare acts
   (India Code) and your state's rules; add state-specific tenancy and labour rules.

## Extensions (for "future work")

- Fine-tune **InLegalBERT / MuRIL** for the classifier and use multilingual sentence embeddings + FAISS for retrieval.
- Add speech input (Whisper) and translation (IndicTrans2) for voice-based access.
- Cox/DeepSurv model, state-level random effects, conformal prediction intervals for forecasts.
- Document helper that drafts a legal notice for a lawyer to review.
- Evaluation with law students or a DLSA volunteer (human study).

## Likely viva questions

- **Why char n-grams?** Works across Devanagari and romanised Hindi with spelling variation, no tokenizer needed.
- **Why Weibull AFT instead of plain regression?** Right-censoring; interpretable; closed-form median/quantiles.
- **How do you stop hallucination?** Answers come from a curated knowledge base; retrieved passages are shown;
  the optional LLM is told to use only the supplied text.
- **Why is synthetic-split accuracy 100%?** It is leakage-prone by design; the honest metric is the hand-written set.
- **Ethics?** Information not advice, disclaimer on every answer, urgent safety routes (112, 181, 1930), human legal aid routing.
