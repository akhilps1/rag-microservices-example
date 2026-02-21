import grpc
from concurrent import futures
from protos.gen import chat_pb2, chat_pb2_grpc
from  services.common.logging_config import setup_logging
from services.chat.clients.embedder_client import EmbedderClient
from services.chat.clients.llm_client import LLMClient
from services.chat.clients.reranker_client import RerankerClient
from services.chat.clients.retrieval_client import RetrievalClient
from services.conversation.pg_conversation_store import PGConversationStore
from services.rag.rag_orchestrator_v2 import RAGOrchestratorV2
from grpc_reflection.v1alpha import reflection
import logging



setup_logging("chat-service")
logger = logging.getLogger(__name__)

class ChatService(chat_pb2_grpc.ChatServiceServicer):

    def __init__(self):
        retrieval = RetrievalClient("retrieval:50051")
        reranker = RerankerClient("reranker:50052")
        llm = LLMClient("llm:50053")
        embedder = EmbedderClient()
        self.orchestrator = RAGOrchestratorV2(retrieval=retrieval,reranker=reranker,llm=llm, embedder=embedder )
        self.store = PGConversationStore()


    
    def StreamChat(self, request_iterator, context):

        try:
            for request in request_iterator:

                state = self.store.load(request.conversation_id)
                stream, state = self.orchestrator.run(
                    request.user_message,
                    state
                )
                
                full_answer = ""

                for token in stream:
                    full_answer += token
                    yield chat_pb2.ServerResponse(res=token, status=0)

                state.history.append(
                    {"role": "user", "text": request.user_message}
                )
                state.history.append(
                    {"role": "assistant", "text": full_answer}
                )

                self.store.save(request.conversation_id, state)

                yield chat_pb2.ServerResponse(res="", status=2)
        
        except Exception as err:
            print("StreamChat fatal error:", err)
            logger.error(f"StreamChat fatal error: {err}")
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

