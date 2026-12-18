"""Command-line version (no Streamlit needed).  Usage: python cli.py "my cheque bounced" [state]"""
import sys
from nyaya.engine import NyayaEngine

if __name__ == "__main__":
    q = sys.argv[1] if len(sys.argv) > 1 else input("Describe your problem: ")
    state = sys.argv[2] if len(sys.argv) > 2 else "Bihar"
    eng = NyayaEngine.load_or_train()
    print(eng.to_text(eng.answer(q, state=state)))
