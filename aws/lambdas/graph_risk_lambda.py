
def handler(event, context):
    return {"signals": [{"name": "graph_ring_risk", "score": 0.1, "confidence": 0.5}]}
