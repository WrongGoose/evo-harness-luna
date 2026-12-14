# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code
- written by: evolved

## Directive

Find and verify a new dungeon branch or transition toward the stated objective. Prefer reachable unexplored frontiers, record results, and avoid retracing known dead ends or retrying blocked edges.

## Returns when

Return when an objective-relevant transition or new branch is confirmed, the chosen frontier is exhausted or blocked, or progress requires a change of objective or route strategy.

## Instructions

Explore dungeons as a graph of confirmed walkable tiles, blocked edges, and observed transitions. Maintain a compact record of explored corridors, failed edges, visited areas, and warp destinations so the same pocket or dead end is not repeatedly traversed. Select the nearest reachable unexplored frontier or untested transition using current map data; do not infer that a listed warp is the objective exit until its destination is verified. After a transition, inspect the new location and update the graph. If repeated movement fails to make progress, stop probing the same region and report the evidence and remaining reachable frontiers.
