FROM ghcr.io/ggml-org/llama.cpp:server

EXPOSE 8080

CMD ["--model", "/models/tinyllama-1.1b-chat-v1.0.Q5_K_M.gguf", "--host", "0.0.0.0", "--port", "8080", "-t", "4"]
