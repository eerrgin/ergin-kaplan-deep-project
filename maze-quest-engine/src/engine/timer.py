"""Elapsed-time tracking using a monotonic clock."""

from time import monotonic


class GameTimer:
    def __init__(self, clock=monotonic):
        self._clock = clock
        self._started_at = None
        self._stopped_at = None

    def start(self):
        if self._started_at is None:
            self._started_at = self._clock()

    def stop(self):
        if self._started_at is not None and self._stopped_at is None:
            self._stopped_at = self._clock()

    @property
    def elapsed(self):
        if self._started_at is None:
            return 0.0
        end = self._stopped_at if self._stopped_at is not None else self._clock()
        return max(0.0, end - self._started_at)

    def reset(self):
        self._started_at = None
        self._stopped_at = None
