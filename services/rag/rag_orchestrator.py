from google.protobuf.json_format import MessageToDict
from services.chat.clients.llm_client import  LLMClient
from services.chat.clients.retrieval_client import  RetrievalClient
from services.chat.clients.reranker_client import  RerankerClient

class RAGOrchestrator:
    def __init__(self, retrieval:RetrievalClient, reranker:RerankerClient, llm:LLMClient):
        self.retrieval = retrieval
        self.reranker = reranker
        self.llm = llm

    def stream_answer(self, question):
        docs = self.retrieval.retrieve(question)
        ranked = self.reranker.rerank(question, docs)

        docs_as_dict = [MessageToDict(message=d, preserving_proto_field_name=True) for d in ranked]

        context = "\n".join(d["text"] for d in docs_as_dict)

        for token in self.llm.stream_generate(question, context):
            yield token
