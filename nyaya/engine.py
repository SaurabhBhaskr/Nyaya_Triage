"""NyayaEngine: ties classifier + retriever + survival model into one grounded answer."""
import os
from pathlib import Path

import pandas as pd

from .classifier import QueryClassifier
from .knowledge_base import CATEGORIES, DISCLAIMER, LEGAL_AID
from .retriever import Retriever
from .survival import WeibullAFT

ROOT = Path(__file__).resolve().parent.parent
MODEL_DIR = ROOT / "models"
DATA_DIR = ROOT / "data"


class NyayaEngine:
    def __init__(self, classifier: QueryClassifier, survival: WeibullAFT, retriever: Retriever = None):
        self.classifier = classifier
        self.survival = survival
        self.retriever = retriever or Retriever()

    @staticmethod
    def load_or_train():
        """Load saved models; train them first (takes a few seconds) if missing."""
        c_path, s_path = MODEL_DIR / "classifier.joblib", MODEL_DIR / "survival.joblib"
        if not (c_path.exists() and s_path.exists()):
            from train import run_training
            run_training(verbose=False)
        return NyayaEngine(QueryClassifier.load(c_path), WeibullAFT.load(s_path))

    def answer(self, query, state="Bihar", forum_tier="Trial / first forum", claim_value="Medium",
               category_override=None):
        top = self.classifier.predict_top(query, k=3)
        confident = self.classifier.is_confident(top)
        cat = category_override or top[0][0]
        info = CATEGORIES[cat]
        passages = self.retriever.search(query, category=cat, k=3)
        delay = self.survival.forecast(cat, state, forum_tier, claim_value)
        return {
            "query": query,
            "category": cat,
            "category_label": info["label"],
            "confident": confident or category_override is not None,
            "alternatives": [(CATEGORIES[c]["label"], p) for c, p in top],
            "info": info,
            "urgent": info.get("urgent", False),
            "passages": passages,
            "delay": delay,
            "legal_aid": LEGAL_AID,
            "disclaimer": DISCLAIMER,
        }

    def to_text(self, ans):
        """Plain-text rendering (used by the CLI and the optional LLM rewriter)."""
        i = ans["info"]
        d = ans["delay"]
        lines = [f"Likely issue: {ans['category_label']}  (confidence {ans['alternatives'][0][1]:.0%})", ""]
        if ans["urgent"]:
            lines += ["!! If you are in danger or money is being lost right now, act immediately: "
                      + "; ".join(i["helplines"]), ""]
        lines += [i["overview"], "", "Relevant law: " + "; ".join(i["laws"]), "Where to go: " + i["forum"], "",
                  "What to do next:"] + [f"  {n}. {s}" for n, s in enumerate(i["steps"], 1)]
        lines += ["", "Documents to collect: " + ", ".join(i["documents"]), "Time limit: " + i["time_limit"],
                  "Cheaper routes: " + "; ".join(i["cheaper_routes"]), "",
                  f"Expected duration for similar cases (demo model): median {d['median_months']:.0f} months; "
                  f"50% of cases are resolved within {d['median_months']:.0f} months, 75% within {d['p75_months']:.0f}, "
                  f"90% within {d['p90_months']:.0f}.", "", LEGAL_AID["text"], "", ans["disclaimer"]]
        return "\n".join(lines)

    def llm_rewrite(self, ans):
        """OPTIONAL: rewrite the grounded answer in simpler words with an LLM.
        Enabled only if the `anthropic` package is installed and ANTHROPIC_API_KEY is set.
        The model is told to use ONLY the supplied text, so facts stay grounded in the knowledge base.
        """
        key = os.environ.get("ANTHROPIC_API_KEY")
        if not key:
            return None
        try:
            import anthropic
            client = anthropic.Anthropic(api_key=key)
            prompt = (
                "Rewrite the following legal information in simple, friendly language for a non-lawyer. "
                "Use ONLY the facts given. Do not add laws, numbers or advice that are not in the text. "
                "If the user wrote in Hindi or Hinglish, reply in the same language.\n\n"
                f"User question: {ans['query']}\n\nInformation:\n{self.to_text(ans)}"
            )
            msg = client.messages.create(
                model=os.environ.get("NYAYA_LLM_MODEL", "claude-sonnet-4-6"), max_tokens=1200,
                messages=[{"role": "user", "content": prompt}])
            return "".join(b.text for b in msg.content if getattr(b, "type", "") == "text")
        except Exception as e:  # network / key / package problems should never break the app
            return f"(LLM rewrite unavailable: {e})"


def load_cases() -> pd.DataFrame:
    p = DATA_DIR / "cases.csv"
    if not p.exists():
        from train import run_training
        run_training(verbose=False)
    return pd.read_csv(p)
