"""Passage retriever (TF-IDF cosine similarity).

Swap-in upgrade: replace the vectoriser with multilingual sentence embeddings
(e.g. sentence-transformers 'paraphrase-multilingual-MiniLM-L12-v2') and a FAISS index.
The rest of the pipeline does not change.
"""
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .knowledge_base import build_chunks


class Retriever:
    def __init__(self):
        self.chunks = build_chunks()
        self.vec = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True, stop_words="english")
        self.matrix = self.vec.fit_transform([c["text"] for c in self.chunks])

    def search(self, query, category=None, k=3, boost=0.25):
        """Return top-k passages; passages from the predicted category get a score boost."""
        q = self.vec.transform([query])
        sims = cosine_similarity(q, self.matrix)[0]
        if category:
            sims = sims + np.array([boost if c["category"] == category else 0.0 for c in self.chunks])
        idx = np.argsort(-sims)[:k]
        return [dict(self.chunks[i], score=float(sims[i])) for i in idx]
