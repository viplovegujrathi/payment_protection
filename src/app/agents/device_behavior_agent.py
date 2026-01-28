from typing import Dict, Any
from app.data.schema import PaymentRequest


async def assess(payment: PaymentRequest, features: Dict[str, Any]) -> Dict[str, Any]:
    # Device & behavioral biometrics stub
    return {"anomaly": False, "score": 0.1}