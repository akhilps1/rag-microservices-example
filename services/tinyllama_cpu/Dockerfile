FROM ghcr.io/ggml-org/llama.cpp:server

EXPOSE 8080

CMD ["--model", "/models/Llama-3.2-3B-Instruct-Q6_K.gguf", "--host", "0.0.0.0", "--port", "8080", "-t", "4",  "--ctx-size", "4096"]


# FROM ghcr.io/ggml-org/llama.cpp:server

# EXPOSE 8080

# CMD sh -c "\
#     /app/llama-server \
#     --model /models/Llama-3.2-3B-Instruct-Q6_K.gguf \
#     --host 0.0.0.0 \
#     --port 8080 \
#     -t 4 \
#     --prompt-cache /models/cache.bin \
#     & sleep 5 && \
#     curl -s http://localhost:8080/health && \
#     curl -X POST http://localhost:8080/v1/completions \
#     -H 'Content-Type: application/json' \
#     -d '{\"prompt\":\"warmup\",\"max_tokens\":1}' \
#     && wait"
