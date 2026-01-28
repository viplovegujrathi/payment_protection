from app.data.schema import PaymentRequest, RiskSignal
from app.agents.auth_decision_agent import AuthDecision


async def explain(payment: PaymentRequest, risk: RiskSignal, auth: AuthDecision, routing: dict) -> str:
    # Minimal, deterministic explanation (replaceable by LLM)
    return (
        f"Risk score {risk.score:.2f}; auth action {auth.action}; routed to {routing.get('psp')}."
    )

