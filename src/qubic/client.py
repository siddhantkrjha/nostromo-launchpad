from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Dict, Optional
import httpx


@dataclass
class QubicConfig:
    base_url: str = "http://localhost:8545"  # placeholder endpoint
    timeout_s: float = 10.0


class QubicClient:
    """Minimal HTTP client facade for Qubic endpoints.

    NOTE: This is a placeholder until real Qubic API/SDK details are confirmed.
    """

    def __init__(self, config: Optional[QubicConfig] = None):
        self.config = config or QubicConfig()
        self._client = httpx.AsyncClient(base_url=self.config.base_url, timeout=self.config.timeout_s)

    async def get_chain_info(self) -> Dict[str, Any]:
        # Mocked result for now
        return {"network": "qubic", "chain_id": "unknown", "mock": True}

    async def broadcast_tx(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        # Mock broadcast. Replace with real call when available.
        return {"tx_hash": "0xmock", "accepted": True, "payload": payload}

    async def close(self) -> None:
        await self._client.aclose()
