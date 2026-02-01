from agents.base import BaseAgent

class ExplanationAgent(BaseAgent):
    def run(self, input_data):
        return {
            "explanation": (
                f"Detected intent '{input_data['intent']}' "
                f"with confidence {input_data['confidence']}. "
                f"Predicted blocker '{input_data['blocker']}', "
                f"severity '{input_data['severity']}'. "
                f"Triggered proactive action."
            )
        }
