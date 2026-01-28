
def handler(event, context):
    signals = []
    for branch in event.get("ParallelResults", []):
        signals += branch.get("signals", [])
    overall = sum(s.get("score", 0) for s in signals) / max(len(signals), 1)
    return {"overall": overall, "signals": signals}
