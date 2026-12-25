import httpx
import asyncio
import os
# Created once at module import time (outside the event handler)
_client = httpx.AsyncClient(base_url=os.getenv("BACKEND_API_BASE_URL") or
                            "http://127.0.0.1:8000",
                            timeout=10.0,
                            verify=False
                            )

async def get_client() -> httpx.AsyncClient:
    global _client
    if _client.is_closed:
        # Run client creation in a worker thread if it ever needs to be recreated
        _client = await asyncio.to_thread(
            httpx.AsyncClient, base_url=os.getenv("BACKEND_API_BASE_URL") or "http://localhost:8080", timeout=10.0, verify=False
        )
    return _client

