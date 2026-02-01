from agents.base import BaseAgent

class PlannerAgent(BaseAgent):
    def run(self, input_data):
        blocker = input_data["blocker"]
        severity = input_data["severity"]

        if severity == "high":
            action = "generate_test_fix"
        else:
            action = "observe"

        return {
            "action": action,
            "rationale": blocker
        }
