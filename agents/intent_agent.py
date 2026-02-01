from agents.base import BaseAgent
from utils.llm import call_llm
import json

class IntentAgent(BaseAgent):
    def run(self, input_data):
        signal = input_data["signal"]

        prompt = f"""
        You are an intent inference agent.

        Given the following signal, infer user intent.

        Return STRICT JSON only:
        {{
          "intent": "string",
          "confidence": number between 0 and 1
        }}

        Signal:
        {signal}
        """

        response = call_llm(prompt)
        intent_data = json.loads(response)

        return intent_data
