# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Explore the current dungeon toward the active objective, prioritizing reachable untested transitions and verifying each map change.

## Returns when

Signal completion on reaching the objective-relevant exit or destination; otherwise return the tested transitions, current frontier, and the next verified route step.

## Instructions

Explore dungeons systematically in service of the active objective. Track the current floor, coordinates, known transitions, tested transitions, and which transitions have actually led toward the objective. Use fresh map data and reachability analysis to select an untested, accessible frontier; do not repeatedly traverse a known corridor without a specific route goal. Verify each floor transition from the resulting game state. Distinguish a return entrance from a progress exit, and do not declare a route complete merely because a warp was reached. If a transition is inaccessible or a route assumption is disproven, record that result and choose another frontier instead of repeating the attempt. Use only confirmed callable skills; never guess IDs.
