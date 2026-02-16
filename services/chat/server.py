import grpc
from concurrent import futures

from protos.gen import chat_pb2, chat_pb2_grpc

from services.chat.clients.llm_client import LLMClient
from services.chat.clients.reranker_client import RerankerClient
from services.chat.clients.retrieval_client import RetrievalClient
from services.rag.rag_orchestrator import RAGOrchestrator
from grpc_reflection.v1alpha import reflection




class ChatService(chat_pb2_grpc.ChatServiceServicer):

    def __init__(self):
        retrieval = RetrievalClient("retrieval:50051")
        reranker = RerankerClient("reranker:50052")
        llm = LLMClient("llm:50053")
        self.orchestrator = RAGOrchestrator(retrieval=retrieval,reranker=reranker,llm=llm )

    def StreamChat(self, request_iterator, context):


        try:
            for request in request_iterator:
                question = request.user_message
                sender_id  = request.sender_id
                conversation_id = request.conversation_id
                print(f"User: {question}")

                try:
                    for token in self.orchestrator.stream_answer(question):
                        yield  chat_pb2.ServerResponse(
                            res=token,
                            status=0  # STREAMING
                        )

                    yield  chat_pb2.ServerResponse(
                        res="",
                        status=2  # DONE
                    )

                except Exception as err:
                    print("Orchestrator error:", err)

                    yield  chat_pb2.ServerResponse(
                        res=f"Error generating response {err}",
                        status=1
                    )

        except Exception as err:
            print("StreamChat fatal error:", err)
            context.abort(
                grpc.StatusCode.INTERNAL,
                f"Internal server error {err}"
            )


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    chat_pb2_grpc.add_ChatServiceServicer_to_server(
        ChatService(), server
    )

    SERVICE_NAMES = (
            chat_pb2.DESCRIPTOR.services_by_name["ChatService"].full_name,
            reflection.SERVICE_NAME,
    )

    reflection.enable_server_reflection(SERVICE_NAMES, server)

    server.add_insecure_port("[::]:50054")
    server.start()
    print("🚀 Chat Gateway running on port 50054")
    server.wait_for_termination()


if __name__ == "__main__":
    serve()

