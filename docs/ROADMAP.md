# Engineering Roadmap

This roadmap distinguishes foundations from future work; an item is not a feature-completion claim.

## Foundation
- [x] Organize algorithms, engine, mechanics, levels and tests as separate areas.
- [ ] Publish a complete module map and dependency graph.
- [ ] State supported Python versions and clean-checkout test instructions.
- [ ] Audit public functions for input contracts and consistent errors.

## Reliability
- [ ] Add CI for supported Python versions.
- [ ] Establish a coverage baseline.
- [ ] Add property-based or exhaustive small-grid checks where useful.
- [ ] Test save-data schema evolution and corrupted-input handling.
- [ ] Introduce static typing incrementally.

## Algorithmic depth
- [ ] Document time and space complexity for each algorithm.
- [ ] Compare BFS, Dijkstra and A* on identical deterministic fixtures.
- [ ] Verify heuristic assumptions and edge cases.
- [ ] Add reproducible maze-generation benchmarks.
- [ ] Evaluate graph representation trade-offs.

## Engineering systems
- [ ] Define stable engine interfaces and event contracts.
- [ ] Add architecture decision records for major changes.
- [ ] Define serialization and versioning boundaries.
- [ ] Profile before optimizing hot paths.
- [ ] Document compatibility and deprecation policy.

## Release readiness
- [ ] Add changelog and semantic versioning policy.
- [ ] Add security and dependency review checklist.
- [ ] Publish reproducible release artifacts when packaging is introduced.
