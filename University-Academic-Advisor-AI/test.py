from agents.retriever import RetrieverAgent
from agents.advisor import AdvisorAgent

retriever = RetrieverAgent()
advisor = AdvisorAgent()

question = "How is GPA calculated?"

context = retriever.search(question)

print("Retrieved Context:")
print(context)

print("\nAI Answer:\n")

answer = advisor.generate_advice(question, context)

print(answer)