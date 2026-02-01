from agents.base import BaseAgent
from utils.llm import call_llm
import json

class PredictionAgent(BaseAgent):
    def run(self, input_data):
        intent = input_data["intent"]

        prompt = f"""
        Given this intent:
        "{intent}"

        Predict the next likely blocker.

        Return STRICT JSON:
        {{
          "blocker": "string",
          "severity": "low | medium | high"
        }}
        """

        response = call_llm(prompt)
        prediction = json.loads(response)

        return prediction
