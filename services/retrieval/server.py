import grpc
from concurrent import futures
from protos.gen import retrieval_pb2_grpc,  retrieval_pb2, common_pb2
from grpc_reflection.v1alpha import reflection
from  services.retrieval.utlis.bootstrap import create_retriever

class RetrievalServer(retrieval_pb2_grpc.RetrievalServiceServicer):
    def __init__(self):
        self.retriever = create_retriever()

    def Retrieve(self, request, context):
        try:
            docs = self.retriever.retrieve(
            request.query,
            request.top_k,
            dict(request.filters))

            print (docs)

            return retrieval_pb2.RetrieveResponse(
                documents=[
                    common_pb2.Document(
                        id=d["id"],
                        text=d["text"],
                        priority= int(d["priority"]),
                        country_name=d["country_name"],
                        course_level=d["course_level"],
                        course_level_name=d["level_name"],
                        university_name=d["university"],
                        university_priority=d["university_priority"],
                        intake_list=d["intake_list"],
                        intake_type=d["intake_type"],
                        is_rolling_intake=bool(d["is_rolling_intake"]),
                        course_fees= self.safe_float(d["course_fees"]),
                        currency_type=d["currency_type"],
                        next_intake=d['next_intake']
                    ) for d in docs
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
    retrieval_pb2_grpc.add_RetrievalServiceServicer_to_server(
        RetrievalServer(), server
    )

    SERVICE_NAMES = (
        retrieval_pb2.DESCRIPTOR.services_by_name["RetrievalService"].full_name,
        reflection.SERVICE_NAME,
    )

    reflection.enable_server_reflection(SERVICE_NAMES, server)


    
    server.add_insecure_port("[::]:50051")
    server.start()
    print("🚀 gRPC RetrievalServer running on port 50051")
    server.wait_for_termination()

 

if __name__ == "__main__":
    serve()
# cDEQF9Qp63giLz5%