
from sentence_transformers import CrossEncoder
import math
import base64
import urllib.parse



class Reranker:
    def __init__(self, model_name:str):
        self.model = CrossEncoder(model_name)

    def rerank(self, query, docs, top_k):
        
        scores = self.model.predict([(query, d["text"]) for d in docs])
        scored = []

        for score, row in zip(scores, docs):         
            next_intake = row['next_intake']
            intake_score = self.intake_score(next_intake)
            fnorm_relevance = self.normalize(score, -10, 10)
            norm_intake = self.normalize(intake_score, 0, 100)
            norm_priority = row.get("priority", 0)

            final_score = (
                fnorm_relevance * 0.6 +
                norm_intake * 0.3 +
                norm_priority * 0.1
            )

            row['detail_link'] = self.create_link(code='23285', item_id=row['id'],type_=1 )
            scored.append((final_score, row))

        scored.sort(reverse=True, key=lambda x: x[0])
        return [doc for _, doc in scored[:top_k]]
    


    def intake_score(self,next_intake, max_score=100, decay=0.35):
        if next_intake is None:
            return 0
        return max_score * math.exp(-decay * next_intake)
    
    def normalize(self,x, min_v, max_v):
        return (x - min_v) / (max_v - min_v + 1e-6)

    
    def create_link(self, code: str, type_: int | None, item_id: int | None) -> str:
        print(f"Item Id: {item_id}")
        text = f"{type_}-{item_id or 0}"
        if code:
            text = f"{text}-{code}"

        encoded = base64.b64encode(text.encode("utf-8")).decode("utf-8")
        encrypted = urllib.parse.quote(encoded)

        url = f"https://assisteduapp.firebaseapp.com?referrer={encrypted}"
        return url
