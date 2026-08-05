from utils.llm import get_llm


class AdvisorAgent:

    def __init__(self):
        self.llm = get_llm()

    def answer(self, question, context="", plan=None):
        return self.generate_advice(question, context)

    def generate_advice(self, question, context):
        if self.llm is None:
            return (
                "⚠️ The advisor could not be initialized because the GROQ_API_KEY "
                "environment variable is missing. Add it to your .env file and restart the app."
            )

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