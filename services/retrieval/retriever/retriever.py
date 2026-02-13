from services.retrieval.repository.course_repository import  CourseRepository

from services.retrieval.filters.filters import FilterRegistry


class Retriever:
    def __init__(self, index, embedding_model, documents, repo:CourseRepository, filter_registry:FilterRegistry):
        self.index = index
        self.model = embedding_model
        self.documents = documents
        self.repo = repo
        self.filters = filter_registry

    def retrieve(self, query, top_k, filters=None):
        print(filters)
        query_vec = self.model.encode([query]).astype("float32")
        _, indices = self.index.search(query_vec, top_k * 5)

        candidate_docs = [
            self.documents[i]
            for i in indices[0]
            if i != -1 and i < len(self.documents)
        ]

        if not filters:
            return candidate_docs[:top_k]

        results = []

        for row in candidate_docs:
            if all(
                self.filters.apply(k, v, row)
                for k, v in filters.items()
            ):
                results.append(row)

            if len(results) >= top_k:
                break
        return results





