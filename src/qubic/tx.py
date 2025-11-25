from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Dict
import time


@dataclass
class Transaction:
    to: str
    data: Dict[str, Any]
    nonce: int
    gas_limit: int = 100000
    created_at: float = field(default_factory=lambda: time.time())


class TxBuilder:
    def __init__(self):
        self._nonce_counter = int(time.time())

    def build(self, to: str, data: Dict[str, Any], gas_limit: int = 100000) -> Transaction:
        self._nonce_counter += 1
        return Transaction(to=to, data=data, nonce=self._nonce_counter, gas_limit=gas_limit)
