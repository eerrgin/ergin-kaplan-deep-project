# Quality & Testing Strategy

## Test pyramid
1. **Unit tests:** deterministic tests for algorithms, domain rules and mechanics.
2. **Integration tests:** interactions across engine services and persisted state.
3. **System tests:** representative end-to-end level scenarios.
4. **Performance tests:** repeatable workloads with recorded environment metadata.

## Required cases
For graph and grid algorithms test empty input, single node, disconnected graph, blocked target, invalid coordinates, equal-cost alternatives, cycles and weight constraints as applicable.

For stateful engine code test valid and rejected transitions, repeated commands, boundary state, reset behavior and event consistency.

For persistence test round-trip, missing fields, unknown schema version, malformed payload and safe failure. Never load untrusted serialized data using unsafe object deserialization.

## Reproducibility
- Use fixed seeds for randomized fixtures.
- Keep test data small and understandable.
- Avoid timing assertions in ordinary unit tests.
- Record Python version and platform for benchmark reports.
- Make test commands runnable from a clean checkout.

From maze-quest-engine/ run:
    python -m unittest discover -s tests -v
