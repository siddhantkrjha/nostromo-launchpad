from qubic.client import QubicClient
from qubic.tx import TxBuilder
from qubic.wallet import Wallet
import pytest
import anyio


@pytest.mark.anyio
async def test_build_and_broadcast_mock():
    client = QubicClient()
    builder = TxBuilder()
    wallet = Wallet.from_env()

    tx = builder.build(to="factory:mock", data={"op": "register_project", "name": "Demo"})
    signed = wallet.sign({"to": tx.to, "data": tx.data, "nonce": tx.nonce})

    res = await client.broadcast_tx({"tx": tx.__dict__, "signed": signed})
    assert res["accepted"] is True
    await client.close()
