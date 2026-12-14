# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Find and verify a dungeon route that advances the active objective. Explore only useful untested connectors, record their actual destinations, and avoid repeating exhausted corridors or transitions.

## Returns when

Return after verifying a transition that advances the objective, or after determining that no untested useful connector is reachable from the current area; report the verified route and remaining uncertainty.

## Instructions

Explore multi-floor dungeons by treating each floor and warp as a graph. Before moving, inspect current game state and map data, then identify reachable connectors and plan a route to a connector that is either untested or has evidence of leading toward the active objective. Track visited floor-coordinate pairs and observed warp transitions, including actual landing coordinates and whether the transition advanced the objective. Do not assume a listed destination or a floor change is progress until verified after crossing. Avoid retesting a connector or retracing a corridor unless new evidence makes it useful. If a candidate is unreachable from the current connected component, mark it as such and stop routing toward it. When a connector returns to a previously explored floor, compare the landing point and newly accessible branches against recorded state; if it reveals no new route, mark it exhausted and choose another option. Navigate using confirmed walkable steps, rechecking state after transitions, battles, blocked movement, or unexpected results. If all reachable connectors are exhausted or progress cannot be established, return a concise report of explored transitions, unresolved routes, and the next useful exploration target rather than repeating a route.
