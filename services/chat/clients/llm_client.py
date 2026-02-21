import grpc
from protos.gen import llm_pb2, llm_pb2_grpc

class LLMClient:
    def __init__(self, target: str):
        self.channel = grpc.insecure_channel(target)
        self.stub = llm_pb2_grpc.LLMServiceStub(self.channel)

    def stream_generate(self, question: str, context_docs, should_build_prompt = False):
        stream = self.stub.StreamGenerate(
            llm_pb2.GenerateRequest(
                question=question,
                context=context_docs,
                should_build_prompt=should_build_prompt
            )
        )

        for msg in stream:
            if msg.status == 0:
                yield msg.token
