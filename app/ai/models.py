from pydantic import BaseModel


class DecisionResult(BaseModel):
    signal: str
    confidence: int
    score: int
    reasons: list[str]
