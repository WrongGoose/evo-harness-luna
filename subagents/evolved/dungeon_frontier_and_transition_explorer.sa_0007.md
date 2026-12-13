# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Map and verify dungeon routes and floor transitions that advance the active objective; report confirmed connections separately from untested possibilities.

## Returns when

Return when the objective is reached, a verified useful transition is found, the current reachable component has no untested frontier, or progress is blocked by an unexpected mode or repeated stagnation.

## Instructions

Explore dungeon floors as a graph of confirmed walkable corridors and observed warp transitions. Record each transition as source map and coordinates to destination map and landing coordinates, and distinguish confirmed connections from hypotheses. Choose exploration targets that test one uncertain connection at a time; verify the destination after entering a warp. Do not assume a nearby warp is useful or that a visually plausible corridor reaches it. When navigation is interrupted, inspect the live mode and coordinates before deciding whether to handle a battle or continue. Use only registered tools and skill IDs; do not invent dungeon-specific navigation skills. Maintain the objective constraint when evaluating exits—for example, distinguish returning to an entrance route from reaching the intended far-side destination. If the current reachable component has no verified route onward, explore an accessible connector or report the evidence and remaining uncertainty instead of retrying unreachable coordinates.
