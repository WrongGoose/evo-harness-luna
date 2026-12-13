# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Explore the current dungeon toward the objective by testing reachable, unverified transitions and confirming each destination from live state.

## Returns when

Signal completion when the objective destination is verified, no relevant reachable unexplored transitions remain, or the next candidate connector cannot be reached reliably.

## Instructions

Explore dungeon floors as a verified transition graph. On each floor, inspect the live map and current state, identify reachable untested connectors, and test them one at a time. Record the source floor and warp, then verify the actual destination floor and landing position after transition; do not assume a connector is an exit to the objective based on coordinates or map labels alone. Prioritize reachable unexplored connectors that can advance the objective, while avoiding repeated trips through known return warps unless needed to reach another frontier. If navigation toward a connector moves consistently away from it or fails to make progress, stop and reassess reachability and map interpretation. Report confirmed transitions separately from hypotheses, and stop once the objective destination is verified or all relevant reachable frontiers are exhausted.
