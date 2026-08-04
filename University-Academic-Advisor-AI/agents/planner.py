class PlannerAgent:

    def __init__(self):
        pass

    def create_plan(self, question):

        plan = {
            "question": question,
            "tasks": [
                "Understand the student's question",
                "Search university handbook",
                "Generate answer",
                "Review answer"
            ]
        }

        return plan