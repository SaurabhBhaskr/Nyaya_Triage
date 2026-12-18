"""Run:  python -m pytest -q   (or: python tests/test_core.py)"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import numpy as np
from nyaya.engine import NyayaEngine
from nyaya.survival import WeibullAFT
from nyaya.synth_data import generate_cases


def test_survival_recovers_ordering():
    df = generate_cases(4000, seed=5)
    m = WeibullAFT().fit(df)
    assert m.converged_
    quick = m.forecast("rti", "Bihar")["median_months"]
    slow = m.forecast("property_dispute", "Bihar")["median_months"]
    assert quick < slow


def test_engine_routes_cheque():
    e = NyayaEngine.load_or_train()
    assert e.answer("my cheque bounced")["category"] == "cheque_bounce"


def test_engine_routes_hindi_fir():
    e = NyayaEngine.load_or_train()
    assert e.answer("पुलिस एफआईआर दर्ज नहीं कर रही")["category"] == "fir_police"


if __name__ == "__main__":
    test_survival_recovers_ordering(); test_engine_routes_cheque(); test_engine_routes_hindi_fir()
    print("all tests passed")
