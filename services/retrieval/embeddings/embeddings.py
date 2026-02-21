

import json
import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

from services.retrieval.utlis.utils import doc_hash


class EmbeddingStore:
    def __init__(self, model_name, base_dir):
        self.model = SentenceTransformer(model_name)
        self.base_dir = base_dir
        self.emb_path = f"{base_dir}/embeddings.npy"
        self.hash_path = f"{base_dir}/hashes.json" 
        self.doc_path = f"{base_dir}/documents.json"
        self.index_path = f"{base_dir}/faiss.index"
        os.makedirs(base_dir, exist_ok=True)

    def load_or_create(self, documents):
        embeddings, stored_docs, hash_to_idx = [], [], {}
        if os.path.exists(self.emb_path):
            embeddings = np.load(self.emb_path).tolist()
            stored_docs = json.load(open(self.doc_path))
            hash_to_idx = json.load(open(self.hash_path))

        new_docs, new_hashes = [], []
        for doc in documents:
            h = doc_hash(doc["text"])
            if h not in hash_to_idx:
                new_docs.append(doc)
                new_hashes.append(h)

        if new_docs:
            new_vectors = self.model.encode(
                [d["text"] for d in new_docs],
                batch_size=32,
                convert_to_numpy=True,
                show_progress_bar=True).astype("float32")
            for doc, h, vec in zip(new_docs, new_hashes, new_vectors):
                hash_to_idx[h] = len(stored_docs)
                stored_docs.append(doc)
                embeddings.append(vec.tolist())

        embeddings = np.array(embeddings, dtype="float32")
        dim = embeddings.shape[1]
        index = faiss.IndexFlatL2(dim)
        index.add(embeddings)

        np.save(self.emb_path, embeddings)
        json.dump(stored_docs, open(self.doc_path, "w"))
        json.dump(hash_to_idx, open(self.hash_path, "w"))
        faiss.write_index(index, self.index_path)

        return embeddings, index, stored_docs

