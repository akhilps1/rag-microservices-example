import json
import os
from typing import List

class MetadataStore:
    def __init__(self, doc_path: str, hash_path: str):
        self.doc_path = doc_path
        self.hash_path = hash_path

        self.documents = []
        self.hash_to_index = {}

        self._load()

    def _load(self):
        if os.path.exists(self.doc_path):
            with open(self.doc_path) as f:
                self.documents = json.load(f)

        if os.path.exists(self.hash_path):
            with open(self.hash_path) as f:
                self.hash_to_index = json.load(f)

    def add_documents(self, docs: List[dict], hashes: List[str]):
        start_idx = len(self.documents)

        for i, (doc, h) in enumerate(zip(docs, hashes)):
            self.documents.append(doc)
            self.hash_to_index[h] = start_idx + i

        self._persist()

    def _persist(self):
        with open(self.doc_path, "w") as f:
            json.dump(self.documents, f)

        with open(self.hash_path, "w") as f:
            json.dump(self.hash_to_index, f)

    def get_by_indices(self, indices):
        return [self.documents[i] for i in indices if i < len(self.documents)]
