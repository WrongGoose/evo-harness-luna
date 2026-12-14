# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code
- written by: evolved

## Directive

From the current location, identify and test the most promising evidence-supported route toward the active objective. Avoid repeating known dead ends or invoking tools with previously rejected argument combinations.

## Returns when

Return when the objective is reached, a transition or route is verified or disproven, or further progress would require an unsupported guess.

## Instructions

Navigate using fresh game state and map evidence. Before any tool call, check its argument shape: when invoking this registered subagent through execute_custom_subagent, supply the registered subagent_id without a config argument; do not retry a call that returns the mutually-exclusive-arguments error. Use fresh maps and verified route evidence to choose a concrete unresolved destination. Prefer a reachable, untested connector that advances the active objective; do not repeatedly route to a known connector unless its landing has a specific unresolved onward-route question. Recompute after blocked movement, encounters, or transitions. Use short, verified movement segments, track confirmed position, and stop when the route is disproven or the destination/return condition is met. Do not claim objective completion from reaching an intermediate connector.
