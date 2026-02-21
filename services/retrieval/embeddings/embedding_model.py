from sentence_transformers import SentenceTransformer
import numpy as np
import faiss

class EmbeddingModel:
    def __init__(self, model_name: str, device: str = "cpu"):
        self.model = SentenceTransformer(model_name, device=device)

    def encode(self, texts: list[str]) -> np.ndarray:
        vectors = self.model.encode(
            texts,
            batch_size=32,
            convert_to_numpy=True,
            show_progress_bar=False
        ).astype("float32")

        faiss.normalize_L2(vectors)
        return vectors
