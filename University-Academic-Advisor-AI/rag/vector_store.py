from langchain_chroma import Chroma
from rag.embeddings import get_embedding_model

DB_PATH = "chroma_db"

class VectorStore:

    def __init__(self):
        self.embedding = get_embedding_model()

        self.db = Chroma(
            persist_directory=DB_PATH,
            embedding_function=self.embedding
        )

    def search(self, query, k=3):
        results = self.db.similarity_search(query, k=k)
        return results

    def count(self):
        return self.db._collection.count()