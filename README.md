# University Academic Advisor AI

A Streamlit-based academic advisor assistant for answering university questions using a simple retrieval and planning workflow.

## Overview 

This project provides a chat interface that helps students ask questions about academic policies, coursework, advising, and handbook-related guidance. The app uses:

- Streamlit for the UI
- LangChain / LangGraph for orchestration
- ChromaDB for local vector retrieval
- Hugging Face embeddings for semantic search
- Groq-backed LLM calls for answer generation

## Project Structure

- `streamlit_app.py` – main Streamlit entrypoint
- `agents/` – routing, planning, retrieval, advising, and reflection agents
- `rag/` – embedding and vector-store logic
- `data/` – local knowledge source files such as the university handbook
- `chroma_db/` – persisted vector database
- `utils/llm.py` – LLM configuration

## Features

- Student question input via Streamlit chat UI
- Question routing to retrieve or general-answer flow
- Handbook-based retrieval using ChromaDB
- Advisor answer generation with Groq
- Simple response review step

## Prerequisites

- Python 3.10+
- pip
- A Groq API key

## Setup

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

```powershell
pip install -r requirements.txt
```

4. Create a `.env` file in the project root with:

```env
GROQ_API_KEY=your_groq_api_key_here
```

5. Start the app:

````powershell
python -m streamlit run streamlit_app.py
````

## Notes

- The app uses local ChromaDB persistence under `chroma_db/`.
- If the vector index is missing or outdated, you may need to regenerate or refresh the database content.
- The app is designed for lightweight local academic advising demos and can be expanded for more advanced routing or retrieval workflows.

## License

This project is provided for educational or personal use unless otherwise specified.

## streamlit app
- Streamlit app:[University Academic Advisor AI · Streamlit](https://university-academic-advisor-aigit-8a7dfpefzom5xeojf4fqng.streamlit.app/)
