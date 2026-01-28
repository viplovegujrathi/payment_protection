# File: src/app/api/server.py
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from app.data.schema import PaymentRequest, Decision
from app.orchestrator import orchestrate
from app.config.settings import settings

app = FastAPI(title="Payment Risk Orchestrator", version="0.1.0")


@app.get("/health")
async def health():
    return {"status": "ok", "env": settings.env}


@app.post("/payments/assess", response_model=Decision)
async def assess_payment(req: PaymentRequest):
    try:
        decision = await orchestrate(req)
        return decision
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))