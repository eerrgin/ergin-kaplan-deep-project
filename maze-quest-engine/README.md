# Maze Quest Engine

A modular Python grid and maze simulation engine used as the applied systems laboratory inside Ergin Kaplan Deep Project.

## Scope

The codebase separates graph algorithms, engine services, gameplay mechanics, level data and tests. It includes pathfinding and graph-analysis implementations such as BFS, DFS, A*, Dijkstra, Bellman–Ford, Floyd–Warshall, graph generation, connectivity and topology utilities. Engine modules cover grid state, movement, inventory, events, progression, scoring, persistence and puzzle mechanics.

## Requirements

- Python 3.10 or newer
- Python standard library only

## Run tests

From this directory:

    python -m unittest discover -s tests -v

## Source map

- src/algorithms/ — graph traversal, shortest paths, generators and metrics
- src/engine/ — state, movement, events, progression and engine services
- src/mechanics/ — doors, keys, traps, switches and puzzle mechanisms
- src/levels/ — authored zones and rooms
- tests/ — unit tests for algorithms and domain behavior
- docs/ — architecture notes, pathfinding and focused engineering assignments

## Engineering contracts

- Coordinates are represented consistently by the consuming module; verify the function docstring before passing tuples.
- Shortest-path routines distinguish unreachable routes from valid paths.
- Dijkstra requires non-negative edge costs.
- A* optimality depends on heuristic assumptions; callers are responsible for supplying a suitable heuristic.
- Keep random generation deterministic in tests by controlling its random source or seed.
- Add tests for invalid input, disconnected maps, boundaries and equal-cost alternatives.

## Learning and engineering route

1. Read the relevant algorithm and identify its invariant.
2. Trace how the engine consumes its result.
3. Run the focused test and the complete test suite.
4. Add one boundary or regression test before changing behavior.
5. Measure performance on reproducible inputs before optimizing.

## License

MIT for this subproject. See [LICENSE](LICENSE). The parent repository has separate documentation and licensing terms.
