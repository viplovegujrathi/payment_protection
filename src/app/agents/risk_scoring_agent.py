from typing import Dict, Any
from app.data.schema import PaymentRequest, RiskSignal


async def assess(
    payment: PaymentRequest,
    features: Dict[str, Any],
    device_signals: Dict[str, Any],
    graph_signals: Dict[str, Any],
) -> RiskSignal:
    # Simple rule-based score stub: base + velocity + device anomaly
    base = 0.3
    if features.get("amount", 0) > 1000:
        base += 0.25
    if features.get("velocity_24h", 0) > 3:
        base += 0.2
    if device_signals.get("anomaly"):
        base += 0.2
    if graph_signals.get("suspicious"):
        base += 0.15
    score = min(base, 0.99)
    signals = {"features": features, "device": device_signals, "graph": graph_signals}
    return RiskSignal(score=score, signals=signals)

