"""Minimal in-process event collection."""

from dataclasses import dataclass, field


@dataclass
class EventLog:
    entries: list[str] = field(default_factory=list)

    def record(self, event):
        if not isinstance(event, str) or not event.strip():
            raise ValueError("event must be non-empty text")
        self.entries.append(event)

    def latest(self, count=5):
        if count < 0:
            raise ValueError("count cannot be negative")
        return self.entries[-count:] if count else []
