
def handler(event, context):
    beh = event.get("user_behavior", {})
    typing_speed = beh.get("typing_speed", 0.5)
    score = 0.7 if typing_speed < 0.2 else 0.2
    return {"signals": [{"name": "behavior_anomaly", "score": score, "confidence": 0.6}]}
