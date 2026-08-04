class RouterAgent:

    def route(self, question):

        question = question.lower()

        if "gpa" in question:
            return "GPA"

        elif "course" in question:
            return "COURSE"

        elif "semester" in question:
            return "SEMESTER"

        else:
            return "GENERAL"