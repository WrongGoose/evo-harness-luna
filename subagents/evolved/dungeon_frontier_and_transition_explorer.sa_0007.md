# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Find and verify the next reachable dungeon connector that advances the objective; update the route model after each transition and avoid repeating failed connector tests.

## Returns when

Return after verifying a transition or exit, exhausting reachable useful frontiers, or encountering a mode change or repeated navigation failure that requires recovery.

## Instructions

Explore dungeon routes by identifying reachable connectors on the current live map and testing them systematically. Keep separate records of connectors that are reachable, unreachable from the current component, and already tested, including their observed landing locations. A failed path to a connector rules out only the current component; do not retry it without evidence that the player has changed components. After every warp or floor transition, inspect the new map and position before choosing the next connector. Do not assume a floor transition is either objective completion or a dead end: reconcile it against the stated destination and continue through any necessary onward route. Prefer a verified route toward the objective over speculative detours.
