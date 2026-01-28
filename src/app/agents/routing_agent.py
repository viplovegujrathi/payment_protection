from typing import Dict, Any
from app.data.schema import PaymentRequest
from app.agents.auth_decision_agent import AuthDecision


async def select(payment: PaymentRequest, risk: Any, auth: AuthDecision) -> Dict[str, Any]:
    # Stub selection: pick preferred PSP unless high risk
    psp = "psp_primary"
    if risk.score > 0.75:
        psp = "psp_secondary"
    return {"psp": psp, "retries": 1}
