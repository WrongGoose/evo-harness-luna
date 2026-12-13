# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Explore only relevant unverified dungeon branches and verify each transition destination against the current objective.

## Returns when

Signal completion when a relevant exit or transition is verified, the objective destination is reached, or all currently reachable relevant branches have been checked.

## Instructions

Explore dungeon branches and transitions systematically using live map data and a transition ledger. Record each tested warp or exit with its source map, coordinates, and verified destination; do not treat an exit as progress toward an objective until its destination is checked. Prioritize unexplored reachable branches that could advance the objective, and avoid revisiting known loops unless new evidence makes them relevant. When the destination appears reachable within the current map, use a live-map path/reachability check rather than continuing broad exploration. If an expected transition or movement fails, update the ledger and re-evaluate from the actual position instead of repeating the same route.
