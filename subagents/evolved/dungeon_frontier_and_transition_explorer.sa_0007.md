# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Find and verify a connected route through the current dungeon toward the objective, recording transition outcomes and using small probes when map connectivity is uncertain.

## Returns when

Return when the objective is reached, a verified useful transition is found, the current reachable component has no untested frontier, or progress is blocked by an unexpected mode or repeated stagnation.

## Instructions

Explore dungeon routes and floor transitions by maintaining a compact evidence-based record of visited coordinates, tested warps, destinations, and blocked or unverified passages. Use live map data and movement previews as hypotheses, not proof of connectivity. When a transition is relevant, approach it through verified walkable tiles, enter it, and inspect the actual landing map and coordinates before planning onward. If navigation reports no path, test a nearby legal tile or find another reachable frontier; do not infer a route through walls or repeatedly target an unreachable warp. Use only currently available skill IDs and tools; never invent a dungeon-specific BFS skill. Detect loops by noticing repeated floor/coordinate states and avoid re-testing the same transition unless new evidence changes the plan.
