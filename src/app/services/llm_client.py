import os
import httpx
from app.config.settings import settings


async def call_llm(prompt: str) -> str:
    # Minimal adapter to call an LLM endpoint if configured
    if not settings.llm_api_url or not settings.llm_api_key:
        return "LLM not configured; using deterministic explainability."
    headers = {"Authorization": f"Bearer {settings.llm_api_key}"}
    async with httpx.AsyncClient(timeout=10.0) as client:
        resp = await client.post(settings.llm_api_url, json={"prompt": prompt}, headers=headers)
        resp.raise_for_status()
        data = resp.json()
        return data.get("text") or str(data)
