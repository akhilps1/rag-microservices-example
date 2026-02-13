FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY services/llm/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY services/llm /app/services/llm
COPY protos /app/protos

EXPOSE 50053

CMD ["python", "-m", "services.llm.server"]