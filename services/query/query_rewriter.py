from services.chat.clients.llm_client import LLMClient


class QueryRewriter:
    def __init__(self, llm: LLMClient):
        self.llm = llm

    def rewrite(self, question: str, recent_history: list[str]):
        history_text = "\n".join(recent_history)

        prompt = f"""
            Rewrite the user's latest question into a
            standalone search query.

            Conversation:
            {history_text}

            User question:
            {question}

            Rewritten standalone query:
            """

        rewritten = ""

        for token in self.llm.stream_generate(prompt, ""):
            rewritten += token

        return rewritten.strip()
