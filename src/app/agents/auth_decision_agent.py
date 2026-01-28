from typing import NamedTuple
from app.data.schema import PaymentRequest
from app.data.schema import RiskSignal


class AuthDecision(NamedTuple):
    action: str  # 'none', 'step_up', 'reject'
    method: str  # e.g., 'passkey', '3DS', ''


async def decide(payment: PaymentRequest, risk: RiskSignal) -> AuthDecision:
    # Simple policy:
    if risk.score > 0.8:
        return AuthDecision(action="reject", method="")
    if risk.score > 0.5:
        return AuthDecision(action="step_up", method="3DS")
    return AuthDecision(action="none", method="")
