from dataclasses import dataclass, field
from datetime import datetime, timezone
import json, hashlib

def now_iso():
    return datetime.now(timezone.utc).isoformat()

@dataclass
class Factory:
    state: str = "Idle"
    events: list = field(default_factory=list)
    instances: list = field(default_factory=list)

    def emit(self, event_type, actor, payload):
        ev = {"event_type": event_type, "timestamp": now_iso(), "actor": actor, "payload": payload}
        self.events.append(ev)
        self.apply(ev)

    def apply(self, ev):
        if self.state == "Idle" and ev["event_type"] == "deploy_request":
            self.state = "Deploying"
        elif self.state == "Deploying" and ev["event_type"] == "deploy_success":
            self.state = "Idle"
            self.instances.append(ev["payload"].get("instance_id"))
        elif self.state == "Deploying" and ev["event_type"] == "deploy_failed":
            self.state = "Failed"
        elif self.state in ("Idle","Failed") and ev["event_type"] == "decommission":
            self.state = "Idle"
        else:
            raise ValueError(f"Invalid factory transition: {self.state} + {ev['event_type']}")

    def snapshot(self):
        return {"state": self.state, "instances": self.instances, "events": self.events}
