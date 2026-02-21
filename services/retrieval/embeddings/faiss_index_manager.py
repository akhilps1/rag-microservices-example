import faiss
import os
import threading

class FaissIndexManager:
    def __init__(self, index_path: str, use_gpu: bool = False):
        self.index_path = index_path
        self.use_gpu = use_gpu
        self.lock = threading.Lock()
        self.index = self._load_or_create()

    def _load_or_create(self):
        if os.path.exists(self.index_path):
            index = faiss.read_index(self.index_path)
        else:
            # Lazy init – dimension set on first add
            index = None

        if index and self.use_gpu:
            res = faiss.StandardGpuResources()
            index = faiss.index_cpu_to_gpu(res, 0, index)

        return index

    def _create_index(self, dim: int):
        index = faiss.IndexFlatIP(dim)  # Cosine similarity
        if self.use_gpu:
            res = faiss.StandardGpuResources()
            index = faiss.index_cpu_to_gpu(res, 0, index)
        return index

    def add(self, vectors):
        with self.lock:
            if self.index is None:
                self.index = self._create_index(vectors.shape[1])

            self.index.add(vectors)
            self._persist()

    def search(self, query_vectors, top_k: int = 5):
        if self.index is None:
            return [], []

        scores, indices = self.index.search(query_vectors, top_k)
        return scores, indices

    def _persist(self):
        if self.use_gpu:
            cpu_index = faiss.index_gpu_to_cpu(self.index)
            faiss.write_index(cpu_index, self.index_path)
        else:
            faiss.write_index(self.index, self.index_path)
