from rag.vector_store import VectorStore

class RetrieverAgent:

    def __init__(self):
        self.vector_store = VectorStore()

    def search(self, question):

        docs = self.vector_store.search(question)

        if len(docs) == 0:
            return "No relevant information found."

        context = ""

        for doc in docs:
            context += doc.page_content + "\n\n"

        return context