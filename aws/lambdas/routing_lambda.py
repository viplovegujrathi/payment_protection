
def handler(event, context):
    overall = event.get("overall", 0)
    route = "AcquirerA" if overall < 0.4 else "AcquirerB"
    return {"route": route}
