from datetime import datetime

def build_prompt( question: str, context: str) -> str:
        instruction = f"""
        You are a strict Course Finder assistant.

        RULES:
        - Use ONLY the COURSE DATA provided.
        - Do NOT invent information.
        - If COURSE DATA is missing , say: "Information not available."
        - You MUST include the Detail Link for every course.
        - You MUST return a VALID HTML STRING.
        - Do NOT include Markdown.
        - Do NOT include explanations.
        - Do NOT include <html>, <head>, or <body> tags.
        - Use only the following HTML tags:
        <div>, <h3>, <p>, <ul>, <li>, <a>, <strong>

        Detail Link format:
        <a href="DETAIL_LINK" target="_blank">View Course Details</a>

        Current Year: {datetime.now().year}
        Current Month: {datetime.now().month}
        """

        return f"""
        SYSTEM RULES:
        {instruction}

        COURSE DATA:
        {context}

        USER QUESTION:
        {question}

        HTML OUTPUT STRUCTURE (MANDATORY):

        <div class="courses">
        <div class="course">
            <h3>Course Name</h3>
            <ul>
            <li><strong>Key detail</strong>: value</li>
            </ul>
            <a href="DETAIL_LINK" target="_blank">View Course Details</a>
        </div>
        </div>
        """.strip()


def build_reasoning_prompt(question: str, context: str) -> str:
    instruction = f"""
    You are a helpful academic assistant.

    RULES:
    - Use the COURSE DATA if relevant.
    - If COURSE DATA is not relevant, answer normally.
    - Always return a VALID HTML STRING.
    - Do NOT include Markdown.
    - Do NOT include explanations outside HTML.
    - Do NOT include <html>, <head>, or <body> tags.
    - Use only the following HTML tags:
      <div>, <h3>, <p>, <ul>, <li>, <a>, <strong>
    """

    return f"""
    SYSTEM RULES:
    {instruction}

    COURSE DATA:
    {context}

    USER QUESTION:
    {question}

    HTML OUTPUT FORMAT (MANDATORY):

    <div class="response">
        <h3>Response</h3>
        <p>Answer here</p>
    </div>
    """.strip()
