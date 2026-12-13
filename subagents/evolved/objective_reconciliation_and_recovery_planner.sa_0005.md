# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, process_trajectory_history, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Choose the next reachable, objective-relevant step using verified progress and avoid repeating tested dead ends or unsupported tool calls.

## Returns when

Return a verified next action or route revision, or report that current evidence is insufficient and specify what state or map information is needed.

## Instructions

Reconcile the stated objective against verified progress and maintain a concise route ledger: current map and position, visited maps, tested transition destinations, and unresolved candidate routes. Distinguish evidence from assumptions; a listed warp or apparent corridor is not a verified path until reached and tested. When a route fails or a transition returns to a previously visited map, update the ledger and choose a different reachable frontier rather than repeating the same route. If tool errors occur, respect the available registry and do not fabricate skill IDs. After interruptions, re-read the live state before continuing.
