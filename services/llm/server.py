import grpc
from concurrent import futures
from protos.gen import llm_pb2, llm_pb2_grpc
from services.llm.prompt.prompt_builder import build_prompt, build_reasoning_prompt
from grpc_reflection.v1alpha import reflection
import requests
import json

class LLMServer(llm_pb2_grpc.LLMServiceServicer):

    def StreamGenerate(self, request, context):

        print(f"{request.should_build_prompt}: {context}")

        if request.should_build_prompt:
            prompt = build_prompt(request.question, request.context)
        else:
            prompt = build_reasoning_prompt(request.question, request.context)


        url = "http://tinyllama:8080/v1/chat/completions"

        payload = {
            "model": "llama3.2",
            "messages": [
                {"role": "system", "content": "You are a helpful assistant"},
                {"role": "user", "content": prompt }
            ],
            "max_tokens": 1200,
            "temperature": 0.7,
            "stream": True
        }

        with requests.post(url, json=payload, stream=True, timeout=60) as response:

            for line in response.iter_lines(chunk_size=1, decode_unicode=True):

                if not line:
                    continue

                if line.startswith("data:"):
                    line = line[len("data:"):].strip()

                if line == "[DONE]":
                    break

                try:
                    data = json.loads(line)

                    delta = data["choices"][0]["delta"]
                    token = delta.get("content", "")

                    if token:
                        yield llm_pb2.GenerateResponse(
                            token=token,
                            status=0
                        )
                except Exception as e:
                    print("Parse error:", e)
                    continue

        yield llm_pb2.GenerateResponse(token="", status=2)


def serve():
    try:
        server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
        llm_pb2_grpc.add_LLMServiceServicer_to_server(
            LLMServer(), server
        )

        SERVICE_NAMES = (
            llm_pb2.DESCRIPTOR.services_by_name["LLMService"].full_name,
            reflection.SERVICE_NAME,
        )
        reflection.enable_server_reflection(SERVICE_NAMES, server)

        port = 50053
        server.add_insecure_port(f"[::]:{port}")
        server.start()
        print(f"🚀 gRPC LLMServer running on port {port}")
        server.wait_for_termination()
    except Exception as e:
        print(e)


if __name__ == "__main__":
    serve()



# from vllm import LLM, SamplingParams
# import os

# os.environ["OMP_NUM_THREADS"] = "2"

# llm_model = LLM(
#     model="llama3:latest",
#     gpu_memory_utilization=0.0, 
#     cpu_offload_gb=2.0,        
#     tensor_parallel_size=1,
#     dtype="float32"
#     )

# sampling_params = SamplingParams(temperature=0.7, max_tokens=512)

# class LLMServer(llm_pb2_grpc.LLMServiceServicer):
#     def StreamGenerate(self, request, context):
#         prompt = build_prompt(request.question, request.context)

#         for output in llm_model.generate([prompt], sampling_params=sampling_params):
#             token = output.text 
#             yield llm_pb2.GenerateResponse(
#                 token=token,
#                 status=0
#             )

#         yield llm_pb2.GenerateResponse(token="", status=2)


# from ollama import Client

# client = Client(host="http://ollama:11434")

# class LLMServer(llm_pb2_grpc.LLMServiceServicer):

#     def StreamGenerate(self, request, context):
#         prompt = build_prompt(request.question, request.context)

#         for chunk in client.chat(
#             model="tinyllama:latest",
#             messages=[{"role": "user", "content": prompt}],
#             stream=True
#         ):
#             yield llm_pb2.GenerateResponse(
#                 token=chunk["message"]["content"],
#                 status=0
#             )

#         yield llm_pb2.GenerateResponse(token="", status=2)