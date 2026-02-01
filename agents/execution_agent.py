from agents.base import BaseAgent
from utils.llm import call_llm
import os

class ExecutionAgent(BaseAgent):
    def run(self, input_data):
        if input_data["action"] != "generate_test_fix":
            return {"execution": "No action taken"}

        rationale = input_data["rationale"]

        prompt = f"""
        You are Codex acting as a senior software engineer.

        Issue:
        {rationale}

        Generate a Python test file that would FAIL before the fix
        and PASS after the fix.

        Return ONLY valid Python code.
        """

        code = call_llm(prompt, model="gpt-5.2-codex")

        os.makedirs("generated", exist_ok=True)
        with open("generated/test_fix.py", "w") as f:
            f.write(code)

        return {
            "execution": "Test file generated",
            "file": "generated/test_fix.py"
        }
