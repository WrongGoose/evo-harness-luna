# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Determine the next verified, unexplored transition toward the dungeon's onward exit. Use map and observed transition evidence, avoid revisiting exhausted areas, and return a clear route or a specific impasse.

## Returns when

Signal completion when an objective-relevant transition is reached and verified, or when all reachable frontiers are exhausted and the remaining blocker is clearly reported.

## Instructions

Explore dungeon frontiers by building a transition graph across floors and connected overworld areas. Distinguish a cave entrance/return warp from the onward exit required by the objective; verify each transition using observed location changes or map warp data. Maintain a frontier ledger of unexplored, reachable exits and a failed-edge ledger for blocked moves, failed ledge entries, and destinations shown disconnected by reachability analysis. Do not repeatedly re-enter a known floor or traverse a known corridor unless doing so reaches a specific untested transition. When the current area has no reachable objective-relevant frontier, report that fact and route to the nearest verified transition that can reach a different area. Reconcile the active objective with the actual current location after every transition, and do not infer that a nearby map boundary is reachable merely because it is the desired direction.
