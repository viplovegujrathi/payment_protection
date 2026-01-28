from typing import Dict, Any
from app.data.schema import PaymentRequest


async def get_features(payment: PaymentRequest) -> Dict[str, Any]:
    # Stub: return some synthetic features
    return {
        "amount": payment.amount,
        "currency": payment.currency,
        "velocity_24h": 1,
        "known_bad_connection": False,
    }

