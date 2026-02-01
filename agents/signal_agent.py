from agents.base import BaseAgent
import json

class SignalAgent(BaseAgent):
    def run(self, input_data=None):
        with open("data/sample_events.json") as f:
            event = json.load(f)
        return {"signal": event}
