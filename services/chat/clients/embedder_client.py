import requests

class EmbedderClient:
    def __init__(self, url="http://embedder:8002/embed"):
        self.url = url

    def encode(self, texts):
        response = requests.post(
            self.url,
            json={"text": texts[0]}
        )

        response.raise_for_status()

        return [response.json()["embedding"]]
