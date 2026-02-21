import numpy as np

def cosine_sim(a, b):
    a = np.array(a)
    b = np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-8)


class TopicTracker:

    def should_reuse(self, embedder, question, state):
        if not state.topic_embedding:
            return False

        q_vec = embedder.encode([question])[0]
        sim = cosine_sim(q_vec, state.topic_embedding)

        return sim > 0.75
