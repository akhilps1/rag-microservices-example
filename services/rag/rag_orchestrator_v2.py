from typing import Any

from services.conversation.conversation_state import ConversationState
from services.conversation.topic_tracker import TopicTracker
from services.conversation.intent_router import IntentRouter
from services.chat.clients.embedder_client import EmbedderClient
from services.chat.clients.llm_client import LLMClient
from services.chat.clients.reranker_client import RerankerClient
from services.chat.clients.retrieval_client import RetrievalClient
from google.protobuf.json_format import MessageToDict

class RAGOrchestratorV2:

    def __init__(self, retrieval:RetrievalClient, reranker:RerankerClient, llm:LLMClient, embedder:EmbedderClient):
        self.retrieval = retrieval
        self.reranker = reranker
        self.llm = llm
        self.embedder = embedder

        self.router = IntentRouter()
        self.topic_tracker = TopicTracker()

    def run(self, question, state:ConversationState):

        reuse_context = (
            self.router.is_followup(question)
            or self.topic_tracker.should_reuse(
                self.embedder, question, state
            )
        )

        if reuse_context and state.active_docs:
            ranked_docs = state.active_docs
        else:
            docs = self.retrieval.retrieve(question)
            ranked_docs = self.reranker.rerank(question, docs)
            ranked_docs = [MessageToDict(message=d, preserving_proto_field_name=True) for d in ranked_docs]
            state.active_docs = ranked_docs
            state.topic_embedding = \
                self.embedder.encode([question])[0]
            
        context = "\n".join(
            self.build_context(d, i)
            for i, d in enumerate(ranked_docs)
            )
            

        if self.router.is_structured(question) and not reuse_context:
            print(f"🔎 is_structured, {context}")

            return  self.llm.stream_generate(question, context, True) , state
        print(f"🔎 not_structured, {context}")
        stream = self.llm.stream_generate(question, context)

        return stream, state

        
    def build_context(self, doc, idx):
        print(doc['text'])
        return f"""
        Course #{idx+1}
        {doc['text']}
        Detail Link: {doc['detail_link']}
        """
    


