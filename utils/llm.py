from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()


def get_llm():
    api_key = os.getenv("GROQ_API_KEY", "").strip()

    if not api_key:
        return None

    return ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0,
        api_key=api_key
    )