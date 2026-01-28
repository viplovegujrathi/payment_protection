import pytest
import asyncio
from app.data.schema import PaymentRequest
from app.orchestrator import orchestrate


@pytest.mark.asyncio
async def test_orchestrator_basic():
    req = PaymentRequest(
        request_id="req_1",
        payer_id="user_123",
        payee_id="merchant_abc",
        amount=49.99,
        currency="USD",
    )
    decision = await orchestrate(req)
    assert decision.request_id == req.request_id
    assert hasattr(decision, "risk_score")
    assert decision.rationale is not None
