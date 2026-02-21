FOLLOWUP_WORDS = [
    "cheapest", "duration", "fees",
    "scholarship", "first", "second",
    "this", "that"
]

STRUCTURED_QUESTIONS = [
    "fees", "duration", "intake", "university"
]

class IntentRouter:
    def is_followup(self, question: str):
        q = question.lower()
        return any(w in q for w in FOLLOWUP_WORDS)

    def is_structured(self, question: str):
        q = question.lower()
        return any(w in q for w in STRUCTURED_QUESTIONS)
