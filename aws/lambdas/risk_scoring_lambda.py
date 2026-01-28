
def handler(event, context):
    amount = event.get("amount", 0.0)
    score = min(1.0, amount / 1000)
    return {"signals": [{"name": "amount_risk", "score": score, "confidence": 0.8}]}
