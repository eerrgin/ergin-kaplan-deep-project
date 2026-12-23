# Architecture & System Design

## Conceptual layers
- **Domain model:** grid coordinates, cells, rooms, player state, inventory, quests and world rules.
- **Algorithms:** graph traversal, shortest paths, graph generation, connectivity and topology analysis.
- **Engine services:** movement, collision, events, progression, scoring, save/load and command history.
- **Mechanics:** keys, locks, gates, traps, teleporters, switches and puzzle rules.
- **Levels/content:** authored zones and rooms.
- **Tests:** behavior contracts and regression checks.

## Dependency direction
Prefer dependencies that point inward toward stable domain concepts. UI, CLI or rendering adapters should call application services; core algorithms should not depend on presentation code. Avoid circular imports and hidden global state.

## Stateful operations
For each operation document preconditions, state read, mutation, emitted events, postconditions and failure behavior. Mutations should be atomic at the smallest meaningful domain boundary.

## Graph and grid contracts
- Coordinates have one documented ordering convention.
- Bounds are validated at public boundaries.
- Traversability and movement cost are distinct.
- Unreachable destinations are represented explicitly.
- Weighted algorithms reject or document unsupported negative weights.
- A* heuristic assumptions must be stated before claiming optimality.

## Architecture decision records
For significant changes create an ADR containing context, decision, alternatives, consequences and validation plan. Prefer the smallest abstraction that solves the demonstrated problem.
