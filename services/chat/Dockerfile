FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY services/chat/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY services/chat /app/services/chat
COPY services/rag /app/services/rag
COPY services/conversation /app/services/conversation
COPY services/embedder /app/services/embedder
COPY services/common /app/services/common
COPY protos /app/protos

EXPOSE 50054

CMD ["python", "-m", "services.chat.server"]