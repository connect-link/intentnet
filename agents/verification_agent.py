from agents.base import BaseAgent
from utils.llm import call_llm

class VerificationAgent(BaseAgent):
    def run(self, input_data):
        code = input_data["code"]

        prompt = f"""
        Review the following code.
        Identify potential issues or confirm correctness.

        Code:
        {code}
        """

        verdict = call_llm(prompt)
        return {"verification": verdict}
