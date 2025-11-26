import asyncio
import json
import os
import signal
import subprocess
import sys
import time

import pytest
import websockets

API = "http://localhost:8000"

@pytest.fixture(scope="module", autouse=True)
def backend_server():
    env = os.environ.copy()
    proc = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "app.main:app", "--port", "8000"],
        cwd=os.path.join(os.getcwd(), "backend"),
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    for _ in range(60):
        try:
            import httpx
            r = httpx.get(f"{API}/healthz", timeout=1)
            if r.status_code == 200:
                break
        except Exception:
            pass
        time.sleep(0.2)
    yield
    proc.send_signal(signal.SIGTERM)
    try:
        proc.wait(timeout=5)
    except subprocess.TimeoutExpired:
        proc.kill()

@pytest.mark.anyio
async def test_ws_analytics_messages():
    token = "tok_test"
    uri = f"ws://localhost:8000/ws/analytics/{token}"
    msgs = []
    async with websockets.connect(uri) as ws:
        try:
            async for m in ws:
                msgs.append(json.loads(m))
        except Exception:
            pass
    assert any(m.get("tokenId") == token for m in msgs)
