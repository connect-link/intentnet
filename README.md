## Overview

IntentNet is a proactive, intent-aware platform built using a multi-agent AI system.
Instead of waiting for user prompts, IntentNet observes activity signals, infers user intent,
predicts upcoming blockers, and takes action before problems escalate.

This project demonstrates how multiple specialized AI agents can collaborate to enable
earlier, safer, and more effective interventions in real-world developer workflows.


## Problem

Most AI tools today are reactive: they wait for explicit user input before responding.
In real workflows, users often don’t know what to ask, when they will get stuck,
or what will break next.

As a result:
- Failures are detected late
- Context switching increases
- Opportunities for early intervention are missed


## What We Built

We built IntentNet, a multi-agent system that:

1. Observes activity signals (e.g., CI failures, recent commits)
2. Infers user intent with a confidence score
3. Predicts the most likely next blocker
4. Plans an appropriate proactive action
5. Uses Codex as an execution agent to generate real artifacts (tests/code)
6. Verifies and explains why the action was taken

All agents are orchestrated end-to-end in a single workflow.


## Why IntentNet Is Different

Most AI tools are prompt-driven.
IntentNet is intent-driven and proactive.

Key differences:
- Acts before the user asks for help
- Uses confidence thresholds to decide when NOT to act
- Coordinates multiple agents with clear roles and handoffs
- Uses Codex as an execution agent, not just a code assistant
- Produces tangible outputs (e.g., generated test files)

This demonstrates how multi-agent collaboration enables capabilities that a single AI agent cannot reliably achieve.


## System Architecture

Signal → Intent → Prediction → Planning → Execution (Codex) → Verification → Explanation

Agents:
- SignalAgent: Reads activity signals
- IntentAgent: Infers user intent + confidence
- PredictionAgent: Predicts upcoming blockers
- PlannerAgent: Decides if and how to act
- ExecutionAgent: Uses Codex to generate artifacts
- ExplanationAgent: Explains why the system acted


## Demo

### How to Run
```bash
pip install -r requirements.txt
python run.py



---

## 7️⃣ Explicit Codex Callout (VERY IMPORTANT)

```md
## Use of OpenAI & Codex

OpenAI models are used for intent inference, prediction, and agent coordination.
Codex is used as an execution agent to autonomously generate real engineering artifacts,
such as contract tests, based on predicted issues and repository context.

Codex is triggered only when intent confidence and severity thresholds are met,
demonstrating safe and deliberate agentic behavior.


## Summary

IntentNet shows how proactive, intent-based multi-agent systems can move AI
from reactive assistance to anticipatory action.
