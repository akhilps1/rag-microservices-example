from datetime import datetime
import grpc
from protos.gen import retrieval_pb2, retrieval_pb2_grpc

class RetrievalClient:
    def __init__(self, target: str):
        self.channel = grpc.insecure_channel(target)
        self.stub = retrieval_pb2_grpc.RetrievalServiceStub(self.channel)

    def retrieve(self, query: str, top_k: int = 20):
        filters = {}

        filters["next_intake_month"] = str(datetime.now().month)

        response = self.stub.Retrieve(
            retrieval_pb2.RetrieveRequest(
                query=query,
                top_k=top_k,
                filters=filters
            )
        )
        
        return response.documents
