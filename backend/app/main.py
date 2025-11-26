from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any
import asyncio

from .routers import health, projects

app = FastAPI(title="Nostromo Launchpad API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(projects.router, prefix="/api")

@app.get("/")
def root():
    return {"service": "nostromo-backend", "status": "ok"}

# In-memory simulation stores for required endpoints
class WalletConnectPayload(BaseModel):
    address: str

class TokenCreatePayload(BaseModel):
    name: str
    symbol: str
    supply: int

class DeployPayload(BaseModel):
    token_id: str

class PresaleCreatePayload(BaseModel):
    token_id: str
    softcap: int
    hardcap: int

class LiquidityLockPayload(BaseModel):
    token_id: str
    amount: int
    days: int

_STATE: Dict[str, Any] = {"wallets": set(), "tokens": {}, "presales": {}, "liquidity": {}}

@app.post("/api/wallet/connect")
async def wallet_connect(payload: WalletConnectPayload):
    _STATE["wallets"].add(payload.address)
    return {"connected": True, "address": payload.address}

@app.post("/api/token/create")
async def token_create(payload: TokenCreatePayload):
    token_id = f"tok_{abs(hash((payload.name, payload.symbol, payload.supply))) % (10**8)}"
    _STATE["tokens"][token_id] = payload.model_dump() | {"token_id": token_id, "deployed": False}
    return {"ok": True, "token_id": token_id}

@app.post("/api/token/deploy")
async def token_deploy(payload: DeployPayload):
    tok = _STATE["tokens"].get(payload.token_id)
    if not tok:
        return {"ok": False, "error": "token_not_found"}
    tok["deployed"] = True
    return {"ok": True, "token_id": payload.token_id, "deployed": True}

@app.post("/api/presale/create")
async def presale_create(payload: PresaleCreatePayload):
    if payload.token_id not in _STATE["tokens"]:
        return {"ok": False, "error": "token_not_found"}
    _STATE["presales"][payload.token_id] = payload.model_dump()
    return {"ok": True, "presale_id": f"ps_{payload.token_id}"}

@app.post("/api/liquidity/lock")
async def liquidity_lock(payload: LiquidityLockPayload):
    if payload.token_id not in _STATE["tokens"]:
        return {"ok": False, "error": "token_not_found"}
    _STATE["liquidity"][payload.token_id] = payload.model_dump()
    return {"ok": True, "locked": True}

# WebSocket analytics: periodically send fake metrics for the token
@app.websocket("/ws/analytics/{tokenId}")
async def analytics_ws(ws: WebSocket, tokenId: str):
    await ws.accept()
    try:
        for i in range(3):
            await ws.send_json({
                "tokenId": tokenId,
                "price": 1.0 + i * 0.01,
                "volume": 1000 + i * 10,
                "holders": 10 + i,
                "seq": i,
            })
            await asyncio.sleep(0.05)
        await ws.close()
    except WebSocketDisconnect:
        pass
