"""Multilingual (English / Hinglish / Hindi) legal query classifier.

Character n-gram TF-IDF works across scripts without a language-specific tokenizer and is
robust to spelling variation in romanised Hindi. A stronger upgrade path is fine-tuning
InLegalBERT / MuRIL (see README, 'Extensions').
"""
import joblib
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


class QueryClassifier:
    def __init__(self, low_conf=0.30):
        self.low_conf = low_conf
        self.pipe = Pipeline([
            ("tfidf", TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 5), sublinear_tf=True,
                                      lowercase=True, min_df=2)),
            ("clf", LogisticRegression(C=20, max_iter=2000)),
        ])

    def fit(self, texts, labels):
        self.pipe.fit(texts, labels)
        return self

    def predict_top(self, text, k=3):
        proba = self.pipe.predict_proba([text])[0]
        classes = self.pipe.classes_
        order = np.argsort(-proba)[:k]
        return [(str(classes[i]), float(proba[i])) for i in order]

    def is_confident(self, top):
        return top[0][1] >= self.low_conf

    def save(self, path):
        joblib.dump(self, path)

    @staticmethod
    def load(path):
        return joblib.load(path)
