from pydantic import BaseModel, Field
from typing import Dict, Any


class PaymentRequest(BaseModel):
    request_id: str
    payer_id: str
    payee_id: str
    amount: float
    currency: str = "USD"
    metadata: Dict[str, Any] = Field(default_factory=dict)


class RiskSignal(BaseModel):
    score: float
    signals: Dict[str, Any] = Field(default_factory=dict)


class Decision(BaseModel):
    request_id: str
    approved: bool
    risk_score: float
    auth_action: str
    routing: Dict[str, Any]
    rationale: str
