from typing import List
import math
import hashlib


class SimpleEmbeddingModel:
    """
    Lightweight deterministic embedding model.
    Used for demo + testing.
    Replace with real embedding API in production.
    """

    VECTOR_SIZE = 128

    def embed(self, text: str) -> List[float]:
        """
        Deterministic pseudo-embedding using hashing.
        """
        h = hashlib.sha256(text.encode()).digest()
        vector = [b / 255 for b in h[: self.VECTOR_SIZE]]
        return vector


def cosine_similarity(v1: List[float], v2: List[float]) -> float:
    dot = sum(a * b for a, b in zip(v1, v2))
    mag1 = math.sqrt(sum(a * a for a in v1))
    mag2 = math.sqrt(sum(b * b for b in v2))
    return dot / (mag1 * mag2 + 1e-9)


def main():
    model = SimpleEmbeddingModel()
    v1 = model.embed("diabetes management guidelines")
    v2 = model.embed("blood sugar control tips")
    print("Vector length:", len(v1))
    print("Similarity:", cosine_similarity(v1, v2))


if __name__ == "__main__":
    main()
