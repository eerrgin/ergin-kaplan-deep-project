# Systems Lab — Concurrency

**Author:** Ergin Kaplan  
**Scope:** Practical systems engineering, concurrency control and resource management.

This module introduces bounded task execution using Python threads. It is dependency-free and uses only the standard library.

## Why bounded work matters

A worker pool limits the number of threads, but a producer can still enqueue tasks faster than workers finish them. An unbounded pending queue can turn a temporary traffic spike into memory pressure and long tail latency.

~~~python
from concurrency import BoundedExecutor

with BoundedExecutor(max_workers=4, max_in_flight=8) as executor:
    futures = [executor.submit(process_item, item) for item in items]
    results = [future.result() for future in futures]
~~~

At most eight submitted tasks can be running or waiting at once. Further submissions wait for capacity. Pass timeout= to submit to set an admission deadline; a timeout means the task was not submitted.

## Engineering contracts

- **Bounded admission:** running plus queued work never exceeds max_in_flight.
- **Failure-safe capacity:** task exceptions still release their admission slot.
- **Shutdown coordination:** once shutdown begins, new submissions are rejected.
- **Back-pressure:** producers slow down instead of growing an unlimited pending queue.
- **No hidden dependencies:** Python 3.10+ standard library only.

## Run tests

From this directory:

~~~bash
python -m unittest discover -s tests -v
~~~

## Design notes and limitations

- max_workers controls execution parallelism; max_in_flight controls admission.
- Thread pools are useful for I/O-bound workloads. The CPython GIL means pure Python CPU-bound tasks may not execute in parallel; consider process-based execution for those workloads.
- The class does not promise task ordering beyond the executor's behavior.
- Callers should consume Future.result() so task failures are observed.
- This is an educational primitive, not a replacement for production queueing systems with persistence, retries, distributed coordination, or telemetry.

Next topics: cancellation semantics, graceful service shutdown, process pools, queue fairness, and distributed work scheduling.
