from concurrent.futures import ThreadPoolExecutor
from typing import Any
from google.protobuf.json_format import MessageToDict
from services.chat.clients.llm_client import  LLMClient
from services.chat.clients.retrieval_client import  RetrievalClient
from services.chat.clients.reranker_client import  RerankerClient
from services.query.query_rewriter import QueryRewriter

class RAGOrchestrator:
    MAX_CONTEXT_TOKENS = 2800 

    def __init__(self, retrieval:RetrievalClient, reranker:RerankerClient, llm:LLMClient):
        self.retrieval = retrieval
        self.reranker = reranker
        self.llm = llm
        self.rewriter = QueryRewriter(llm)

    def stream_answer(self, question, recent_history):
        docs = self.retrieval.retrieve(question)
        ranked = self.reranker.rerank(question, docs)

        docs_as_dict = [MessageToDict(message=d, preserving_proto_field_name=True) for d in ranked]

        context = "\n".join(self.build_context(d) for d in docs_as_dict)

        for token in self.llm.stream_generate(question, context):
            yield token

    
    def build_context(self, doc:dict[str, Any]) -> str:
        return f"Course: {doc['text']} \nDetail Link: {doc['detail_link']}"


    
# def estimate_tokens(text: str) -> int:
#     """
#     Rough token estimation.
#     Works well enough without tokenizer dependency.
#     """
#     if not text:
#         return 0

#     # average ≈ 1 token per 0.75 words
#     return int(len(text.split()) * 1.3)


