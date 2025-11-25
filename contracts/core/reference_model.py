# contracts/core/reference_model.py
from dataclasses import dataclass, field, asdict
from typing import Dict, List, Optional
from datetime import datetime, timezone
import json
import hashlib

def now_iso():
    return datetime.now(timezone.utc).isoformat()

@dataclass
class Event:
    event_type: str
    timestamp: str
    actor: str
    payload: Dict

    def as_dict(self):
        return {"event_type": self.event_type, "timestamp": self.timestamp, "actor": self.actor, "payload": self.payload}

@dataclass
class ProjectState:
    project_id: str
    owner: str
    state: str = "Draft"
    metadata: Dict = field(default_factory=dict)
    events: List[Dict] = field(default_factory=list)

    def emit(self, event_type: str, actor: str, payload: Dict):
        ev = Event(event_type=event_type, timestamp=now_iso(), actor=actor, payload=payload)
        self.events.append(ev.as_dict())
        self.apply(ev)
        return ev

    def apply(self, event: Event):
        s = self.state
        et = event.event_type

        if s == "Draft" and et == "submit_for_review":
            self.state = "Review"
        elif s == "Review" and et == "request_changes":
            self.state = "Draft"
        elif s == "Review" and et == "approve":
            self.state = "Approved"
        elif s == "Approved" and et == "open_sale":
            self.state = "Funding"
        elif s == "Funding" and et == "finalize_allocation":
            self.state = "Active"
        elif s == "Funding" and et == "cancel_sale":
            self.state = "Cancelled"
        elif s == "Active" and et == "pause_project":
            self.state = "Paused"
        elif s == "Paused" and et == "resume":
            self.state = "Active"
        elif s in ("Active", "Paused") and et == "close_project":
            self.state = "Closed"
        else:
            raise ValueError(f"Invalid transition: state={s} event={et}")

    def snapshot(self):
        return {
            "project_id": self.project_id,
            "owner": self.owner,
            "state": self.state,
            "metadata": self.metadata,
            "events": self.events
        }

    def merkle_like_hash(self):
        s = json.dumps(self.snapshot(), sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(s.encode("utf-8")).hexdigest()

def create_project(project_id: str, owner: str, metadata: Optional[Dict] = None):
    return ProjectState(project_id=project_id, owner=owner, metadata=metadata or {})

if __name__ == "__main__":
    p = create_project("project-1", "team:0xabc", {"name": "Demo Project"})
    print("initial:", p.snapshot())
    p.emit("submit_for_review", actor=p.owner, payload={"notes": "ready"})
    p.emit("approve", actor="reviewer:0xrev", payload={"score": 90})
    p.emit("open_sale", actor=p.owner, payload={"sale_start": "2025-12-01T00:00:00Z"})
    p.emit("finalize_allocation", actor="admin:0xadm", payload={"allocations": []})
    print("final snapshot:", p.snapshot())
    print("digest:", p.merkle_like_hash())
