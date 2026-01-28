import asyncio
from typing import Any
import json


async def publish(topic: str, payload: Any):
    # Best-effort stub: print or write to log in real adapter
    await asyncio.sleep(0)  # simulate async IO
    print(f"EVENT [{topic}]: {json.dumps(payload, default=str)}")

