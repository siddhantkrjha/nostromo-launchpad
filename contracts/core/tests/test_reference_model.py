import pytest
from contracts.core.reference_model import create_project

def test_happy_path():
    p = create_project("p-1", "team:0x1")
    p.emit("submit_for_review", actor=p.owner, payload={})
    p.emit("approve", actor="rev:0x2", payload={})
    p.emit("open_sale", actor=p.owner, payload={})
    p.emit("finalize_allocation", actor="admin", payload={})
    assert p.state == "Active"
    assert len(p.events) == 4

def test_invalid_transition_raises():
    p = create_project("p-2", "team:0x1")
    with pytest.raises(ValueError):
        p.emit("finalize_allocation", actor="admin", payload={})
