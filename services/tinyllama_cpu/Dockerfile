FROM ghcr.io/ggml-org/llama.cpp:server

EXPOSE 8080

CMD ["--model", "/models/Llama-3.2-3B-Instruct-Q6_K.gguf", "--host", "0.0.0.0", "--port", "8080", "-t", "8",  "--ctx-size", "4096"]


