# Performance Engineering Protocol

Performance statements must be supported by measurements.

## Complexity first
Document expected time and space complexity for each algorithm. Explain assumptions such as graph density, edge weights, queue/heap choice and heuristic properties.

## Benchmark protocol
1. Define representative workloads and input sizes.
2. Fix random seeds and record generated inputs.
3. Run multiple repetitions; report median and spread.
4. Record Python version, operating system and hardware context.
5. Separate setup, I/O and algorithm runtime.
6. Compare implementations on identical inputs.

Use cProfile, pstats and timeit where suitable. Profile before optimizing. Record baseline, change, result and correctness tests. Avoid claiming speed from one run or treating Big-O as a wall-clock prediction.
