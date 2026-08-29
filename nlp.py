import re
from typing import Any

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class FAQMatcher:
    """Find the closest FAQ question with TF-IDF and cosine similarity."""

    def __init__(self, faqs: list[dict[str, Any]], minimum_score: float = 0.16) -> None:
        self.faqs = faqs
        self.minimum_score = minimum_score
        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            stop_words="english",
            token_pattern=r"(?u)\b[a-zA-Z][a-zA-Z0-9']+\b",
        )
        self.question_vectors = self.vectorizer.fit_transform(
            self.preprocess(" ".join([faq["question"], *faq.get("phrases", [])]))
            for faq in faqs
        )

    @staticmethod
    def preprocess(text: str) -> str:
        """Normalize user text before vectorization."""
        text = text.lower()
        text = re.sub(r"[^a-z0-9\s']", " ", text)
        return re.sub(r"\s+", " ", text).strip()

    def match(self, question: str) -> dict[str, Any] | None:
        cleaned_question = self.preprocess(question)
        if not cleaned_question:
            return None

        question_vector = self.vectorizer.transform([cleaned_question])
        scores = cosine_similarity(question_vector, self.question_vectors)[0]
        best_index = int(scores.argmax())
        score = float(scores[best_index])

        if score < self.minimum_score:
            return None

        return {**self.faqs[best_index], "score": round(score, 3)}
