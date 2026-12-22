"""Explicit game-state transitions."""

VALID_STATES = {"menu", "playing", "paused", "won", "lost", "quit"}


class StateManager:
    def __init__(self, initial="menu"):
        if initial not in VALID_STATES:
            raise ValueError("unknown game state")
        self._state = initial

    @property
    def state(self):
        return self._state

    def transition(self, target):
        if target not in VALID_STATES:
            raise ValueError("unknown game state")
        if self._state in {"won", "lost", "quit"}:
            raise RuntimeError("finished game cannot transition")
        self._state = target
        return self._state
