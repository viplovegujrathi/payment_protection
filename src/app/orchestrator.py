import asyncio
from typing import Any
from app.data.schema import PaymentRequest, RiskSignal, Decision
from app.agents import (
    device_behavior_agent,
    risk_scoring_agent,
    graph_risk_agent,
    auth_decision_agent,
    routing_agent,
    explainability_agent,
)
from app.services import feature_store, event_bus


async def orchestrate(payment: PaymentRequest) -> Decision:
    # 1. Retrieve features
    features = await feature_store.get_features(payment)

    # 2. Device & behavioral signals (stub)
    device_signals = await device_behavior_agent.assess(payment, features)

    # 3. Graph-based risk (stub)
    graph_signals = await graph_risk_agent.assess(payment, features)

    # 4. Core risk scoring
    risk: RiskSignal = await risk_scoring_agent.assess(payment, features, device_signals, graph_signals)

    # 5. Auth decision (step-up/no-step-up)
    auth = await auth_decision_agent.decide(payment, risk)

    # 6. Routing & retry strategy
    routing = await routing_agent.select(payment, risk, auth)

    # 7. Explainability (LLM stub)
    rationale = await explainability_agent.explain(payment, risk, auth, routing)

    decision = Decision(
        request_id=payment.request_id,
        approved=risk.score < 0.5 and auth.action != "reject",
        risk_score=risk.score,
        auth_action=auth.action,
        routing=routing,
        rationale=rationale,
    )

    # Publish event (best-effort)
    asyncio.create_task(event_bus.publish("payments.decisions", decision.dict()))
    return decision
