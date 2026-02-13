from datetime import datetime


def build_prompt(question: str, context: str) -> str:
    return f"""
You are a Course Finder assistant.

STRICT RULES:
- Use ONLY the provided COURSE DATA.
- If data is missing, output exactly: <div>Information not available.</div>
- Return ONLY valid HTML.
- Do NOT include explanations.
- Do NOT include Markdown.
- Do NOT include <html>, <head>, <body>.
- Allowed tags: <div>, <h3>, <p>, <ul>, <li>, <a>, <strong>
- Every course MUST include:
  <a href="DETAIL_LINK" target="_blank">View Course Details</a>

CURRENT YEAR: {datetime.now().year}
CURRENT MONTH: {datetime.now().month}

COURSE DATA:
{context}

USER QUESTION:
{question}

OUTPUT:
""".strip()



# def build_prompt( question: str, context: str) -> str:
#         instruction = f"""
#         You are a strict Course Finder assistant.

#         RULES:
#         - Use ONLY the COURSE DATA provided.
#         - Do NOT invent information.
#         - If COURSE DATA is missing , say: "Information not available."
#         - You MUST include the Detail Link for every course.
#         - You MUST return a VALID HTML STRING.
#         - Do NOT include Markdown.
#         - Do NOT include explanations.
#         - Do NOT include <html>, <head>, or <body> tags.
#         - Use only the following HTML tags:
#         <div>, <h3>, <p>, <ul>, <li>, <a>, <strong>

#         Detail Link format:
#         <a href="DETAIL_LINK" target="_blank">View Course Details</a>

#         Current Year: {datetime.now().year}
#         Current Month: {datetime.now().month}
#         """

#         return f"""
#         SYSTEM RULES:
#         {instruction}

#         COURSE DATA:
#         {context}

#         USER QUESTION:
#         {question}

#         HTML OUTPUT STRUCTURE (MANDATORY):

#         <div class="courses">
#         <div class="course">
#             <h3>Course Name</h3>
#             <ul>
#             <li><strong>Key detail</strong>: value</li>
#             </ul>
#             <a href="DETAIL_LINK" target="_blank">View Course Details</a>
#         </div>
#         </div>
#         """.strip()