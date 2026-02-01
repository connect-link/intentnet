from agents.signal_agent import SignalAgent
from agents.intent_agent import IntentAgent
from agents.prediction_agent import PredictionAgent
from agents.planner_agent import PlannerAgent
from agents.execution_agent import ExecutionAgent
from agents.explanation_agent import ExplanationAgent

def run_workflow():
    data = {}

    data.update(SignalAgent("signal").run())
    data.update(IntentAgent("intent").run(data))

    # 🔐 Proactive confidence gate
    if data["confidence"] < 0.7:
        return {
            "status": "observing",
            "reason": "Low intent confidence",
            "confidence": data["confidence"]
        }

    data.update(PredictionAgent("predict").run(data))
    data.update(PlannerAgent("plan").run(data))
    data.update(ExecutionAgent("execute").run(data))
    data.update(ExplanationAgent("explain").run(data))

    return data
