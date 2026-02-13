import grpc
from concurrent import futures
from services.reranker.reranker import Reranker
from protos.gen import reranker_pb2_grpc,  reranker_pb2, common_pb2

from grpc_reflection.v1alpha import reflection
from google.protobuf.json_format import MessageToDict




class RerankerServer(reranker_pb2_grpc.RerankerServiceServicer):
    def __init__(self):
        self.reranker = Reranker(model_name="cross-encoder/ms-marco-MiniLM-L-6-v2")

        

    def Rerank(self, request, context):
        try:
            docs_as_dict = [MessageToDict(message=d, preserving_proto_field_name=True) for d in request.documents]

            ranked = self.reranker.rerank(
                request.query,
                docs_as_dict,
                request.top_k
            )

            [print(d)  for d in  docs_as_dict]

            return reranker_pb2.RerankResponse(
                documents=[
                    common_pb2.Document(
                        id= int(d["id"]),
                        text=d["text"],
                        detail_link= d["detail_link"]
                    ) for d in ranked
                ]
            )
        except Exception as e:
            print(e)
    
       
    def safe_float(self,val, default=0.0):
        try:
            if val is None:
                return default
            if isinstance(val, str):
                v = val.strip().lower()
                if v in ("not provided", "na", "n/a", "free", ""):
                    return default
            return float(val)
        except Exception:
            return default

def serve():
    server = grpc.server(futures.ThreadPoolExecutor())
    reranker_pb2_grpc.add_RerankerServiceServicer_to_server(
        RerankerServer(), server
    )
    SERVICE_NAMES = (
        reranker_pb2.DESCRIPTOR.services_by_name["RerankerService"].full_name,
        reflection.SERVICE_NAME,
    )

    reflection.enable_server_reflection(SERVICE_NAMES, server)
    server.add_insecure_port("[::]:50052")
    server.start()
    print("🚀 gRPC RerankerServer running on port 50052")
    server.wait_for_termination()

if __name__ == "__main__":
    serve()
