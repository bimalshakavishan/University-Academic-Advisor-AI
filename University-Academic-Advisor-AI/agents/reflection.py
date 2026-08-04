class ReflectionAgent:

    def review_response(self, advice):

        if len(advice) < 100:
            return "⚠️ The response is too short. More details are recommended."

        return "✅ The response is complete and suitable for the student."