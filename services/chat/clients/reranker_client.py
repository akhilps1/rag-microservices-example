import grpc
from protos.gen import reranker_pb2, reranker_pb2_grpc

class RerankerClient:
    def __init__(self, target: str):
        self.channel = grpc.insecure_channel(target)
        self.stub = reranker_pb2_grpc.RerankerServiceStub(self.channel)

    def rerank(self, query: str, documents, top_k: int = 5):
        response = self.stub.Rerank(
            reranker_pb2.RerankRequest(
                query=query,
                documents=documents,
                top_k=top_k
            )
        )
        return response.documents
