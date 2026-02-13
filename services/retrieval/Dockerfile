FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY services/retrieval/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY services/retrieval /app/services/retrieval
COPY protos /app/protos

EXPOSE 50051

CMD ["python", "-m", "services.retrieval.server"]
