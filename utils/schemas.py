from pydantic import BaseModel

class IntentSchema(BaseModel):
    intent: str
    confidence: float

class PredictionSchema(BaseModel):
    blocker: str
    severity: str

class ActionSchema(BaseModel):
    action: str
    rationale: str
