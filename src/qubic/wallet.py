from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Dict
import os
import hmac
import hashlib


@dataclass
class Wallet:
    address: str
    secret: bytes

    @staticmethod
    def from_env(prefix: str = "WALLET_") -> "Wallet":
        addr = os.getenv(prefix + "ADDRESS", "QUBIC_MOCK_ADDR")
        secret = os.getenv(prefix + "SECRET", "insecure").encode()
        return Wallet(address=addr, secret=secret)

    def sign(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        # Deterministic HMAC-based mock signature
        msg = repr(sorted(payload.items())).encode()
        sig = hmac.new(self.secret, msg, hashlib.sha256).hexdigest()
        return {"address": self.address, "signature": sig}
