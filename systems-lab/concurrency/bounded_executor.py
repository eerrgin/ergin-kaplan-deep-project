"""A thread pool with explicit back-pressure.

ThreadPoolExecutor limits active worker threads but can accept an unbounded
number of pending tasks. This wrapper also bounds submitted-but-unfinished work.
"""
from __future__ import annotations

from concurrent.futures import Future, ThreadPoolExecutor
from threading import BoundedSemaphore, Lock
from typing import Any, Callable


class BoundedExecutor:
    """Thread pool with bounded admission and producer back-pressure.

    max_workers controls parallel execution. max_in_flight caps running plus
    queued work. submit(timeout=...) times out while waiting for admission;
    it does not limit the execution time of the submitted function.
    """

    def __init__(self, max_workers: int, max_in_flight: int | None = None) -> None:
        if isinstance(max_workers, bool) or not isinstance(max_workers, int) or max_workers < 1:
            raise ValueError("max_workers must be a positive integer")
        if max_in_flight is None:
            max_in_flight = max_workers
        if (
            isinstance(max_in_flight, bool)
            or not isinstance(max_in_flight, int)
            or max_in_flight < 1
        ):
            raise ValueError("max_in_flight must be a positive integer")

        self._executor = ThreadPoolExecutor(max_workers=max_workers)
        self._slots = BoundedSemaphore(max_in_flight)
        self._lock = Lock()
        self._closed = False

    def submit(
        self,
        fn: Callable[..., Any],
        /,
        *args: Any,
        timeout: float | None = None,
        **kwargs: Any,
    ) -> Future[Any]:
        """Submit work, waiting for capacity or raising TimeoutError."""
        with self._lock:
            if self._closed:
                raise RuntimeError("cannot submit to a shut down BoundedExecutor")

        if not self._slots.acquire(timeout=timeout):
            raise TimeoutError("no in-flight task slot became available")

        try:
            # Shutdown and executor.submit are serialized by this lock.
            with self._lock:
                if self._closed:
                    raise RuntimeError("cannot submit to a shut down BoundedExecutor")
                future = self._executor.submit(fn, *args, **kwargs)
                future.add_done_callback(lambda _future: self._slots.release())
                return future
        except BaseException:
            self._slots.release()
            raise

    def shutdown(self, wait: bool = True, *, cancel_futures: bool = False) -> None:
        """Reject new work and optionally wait for accepted work to finish."""
        with self._lock:
            self._closed = True
        self._executor.shutdown(wait=wait, cancel_futures=cancel_futures)

    def __enter__(self) -> BoundedExecutor:
        with self._lock:
            if self._closed:
                raise RuntimeError("cannot re-enter a shut down BoundedExecutor")
        return self

    def __exit__(self, exc_type: Any, exc: Any, traceback: Any) -> None:
        self.shutdown(wait=True, cancel_futures=exc_type is not None)
