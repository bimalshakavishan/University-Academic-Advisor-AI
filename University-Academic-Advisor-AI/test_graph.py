from graph import graph

result = graph.invoke({
    "question": "How is GPA calculated?"
})

print("\n========== RESULT ==========\n")

print("PLAN:")
print(result["plan"])

print("\nCONTEXT:")
print(result["context"])

print("\nANSWER:")
print(result["answer"])

print("\nREVIEW:")
print(result["review"])