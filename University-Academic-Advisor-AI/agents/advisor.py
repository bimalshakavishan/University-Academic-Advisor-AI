from utils.llm import get_llm

class AdvisorAgent:

    def __init__(self):
        self.llm = get_llm()

    def generate_advice(self, question, context):

        prompt = f"""
You are a helpful university academic advisor.

Use ONLY the information below.

Context:
{context}

Student Question:
{question}

Answer:
"""

        response = self.llm.invoke(prompt)

        return response.content