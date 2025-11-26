import asyncio
import json
import os
import signal
import subprocess
import sys
import time

import httpx
import pytest
import websockets

API = "http://localhost:8000"

@pytest.fixture(scope="module", autouse=True)
def backend_server():
    # start uvicorn for integration-style tests
    env = os.environ.copy()
    proc = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "app.main:app", "--port", "8000"],
        cwd=os.path.join(os.getcwd(), "backend"),
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    # wait for server
    for _ in range(60):
        try:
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
async def test_full_flow():
    async with httpx.AsyncClient(base_url=API) as client:
        # wallet connect
        r = await client.post("/api/wallet/connect", json={"address": "0xabc"})
        assert r.status_code == 200
        assert r.json()["connected"] is True
        # token create
        r = await client.post("/api/token/create", json={"name": "Test", "symbol": "TST", "supply": 1000})
        assert r.status_code == 200
        token_id = r.json()["token_id"]
        # deploy
        r = await client.post("/api/token/deploy", json={"token_id": token_id})
        assert r.json()["deployed"] is True
        # presale
        r = await client.post("/api/presale/create", json={"token_id": token_id, "softcap": 10, "hardcap": 20})
        assert r.json()["ok"] is True
        # liquidity
        r = await client.post("/api/liquidity/lock", json={"token_id": token_id, "amount": 1000, "days": 7})
        assert r.json()["locked"] is True

    # websocket analytics
    uri = f"ws://localhost:8000/ws/analytics/{token_id}"
    msgs = []
    async with websockets.connect(uri) as ws:
        try:
            async for m in ws:
                msgs.append(json.loads(m))
        except Exception:
            pass
    assert len(msgs) >= 1
