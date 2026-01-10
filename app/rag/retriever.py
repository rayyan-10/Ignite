from typing import List, Dict, Tuple

from app.rag.embeddings import SimpleEmbeddingModel, cosine_similarity


class HealthGuidelineRetriever:
    """
    In-memory RAG retriever for public health guidelines (ADA / AHA).
    Read-only, deterministic, citation-aware.
    """

    def __init__(self, similarity_threshold: float = 0.2) -> None:
        self._model = SimpleEmbeddingModel()
        self._documents: List[Dict[str, object]] = []
        self._similarity_threshold = similarity_threshold

    # -------------------------
    # Indexing (startup-time)
    # -------------------------
    def add_document(self, doc_id: str, text: str, source: str) -> None:
        vector = self._model.embed(text)
        self._documents.append(
            {
                "id": doc_id,
                "text": text,
                "vector": vector,
                "source": source,
            }
        )

    # -------------------------
    # Retrieval (runtime)
    # -------------------------
    def retrieve(self, query: str, top_k: int = 3) -> Tuple[List[str], List[str]]:
        """
        Returns:
        - List of relevant guideline text snippets
        - List of citations (sources)
        """

        if not self._documents:
            return [], []

        query_vec = self._model.embed(query)
        scored: List[Tuple[float, Dict[str, object]]] = []

        for doc in self._documents:
            score = cosine_similarity(query_vec, doc["vector"])  # type: ignore[arg-type]
            if score >= self._similarity_threshold:
                scored.append((score, doc))

        scored.sort(key=lambda x: x[0], reverse=True)

        top_docs = scored[:top_k]

        texts = [doc["text"] for _, doc in top_docs]
        citations = list({doc["source"] for _, doc in top_docs})

        return texts, citations


# -----------------------------
# Smoke Test
# -----------------------------
def main() -> None:
    retriever = HealthGuidelineRetriever()

    retriever.add_document(
        "ada_1",
        "ADA recommends regular blood glucose monitoring and HbA1c checks.",
        "ADA 2024",
    )

    retriever.add_document(
        "aha_1",
        "AHA guidelines suggest maintaining blood pressure below 130/80 mmHg.",
        "AHA 2024",
    )

    texts, citations = retriever.retrieve("How should I manage blood sugar?")

    print("Retrieved context:")
    for t in texts:
        print("-", t)

    print("\nCitations:")
    for c in citations:
        print("-", c)


if __name__ == "__main__":
    main()
