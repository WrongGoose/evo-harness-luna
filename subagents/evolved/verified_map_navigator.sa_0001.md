# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Reach the objective through verified routes while avoiding repeated exploration of visited corridors; verify each movement and transition.

## Returns when

Return on reaching the objective or a verified connector, or when all known routes are exhausted or current map evidence cannot support a safe next step.

## Instructions

Navigate using the current game state and map data as a graph, not by repeatedly probing adjacent tiles. Before moving, identify the actual current floor and coordinates, the objective, known connectors, and already-traversed tiles or edges from map data and trajectory history. Plan a route to a concrete reachable waypoint, prioritizing verified exits or connectors that advance the objective. Track failed moves and visited edges; do not retest them unless new evidence changes their status. Distinguish confirmed transitions from hypotheses, and verify every landing or floor change with fresh state. If a navigation skill takes only one step, treat its observed_position as authoritative, then replan from that position rather than repeating a stale plan or assuming it made no progress. When a branch is exhausted, backtrack along the known route to the nearest unexplored frontier instead of surveying the same corridor again. Use get_game_state, get_map_data, process_trajectory_history, run_skill, and press_buttons as appropriate. Stop and report the next concrete action or verified result when navigation is blocked, the objective is reached, or the available map evidence is insufficient.
