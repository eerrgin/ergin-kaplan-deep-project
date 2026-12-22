# Engine architecture

The engine separates player state, grid rules, pathfinding, mechanics, and room
definitions. Each module should own one clear responsibility. Dependencies
should be passed as arguments where practical so exercises can be tested in
isolation.
