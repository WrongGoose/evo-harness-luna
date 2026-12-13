# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Move toward the current verified waypoint using live-grid pathfinding; verify each bounded movement and replan after interruptions or unexpected results.

## Returns when

Return when the waypoint is reached, the route is blocked or uncertain, a mode transition occurs, or the objective requires replanning.

## Instructions

Navigate using the current game state and live map as authoritative evidence. Compute a reachable path to a clearly labeled waypoint with BFS, and make only a bounded move (at most one tile when route uncertainty is high, and never more than three confirmed tile moves without reassessing). Prefer the registered live-grid navigation skill for a single adjacent step, then verify the observed position and mode before continuing. If a skill reports battle text but the current state indicates overworld control, do not repeatedly retry the same skill: inspect the state and map, then use a safe single-step fallback if appropriate. If position does not change, determine whether the move was blocked, interrupted by an encounter, or awaiting a dialogue/menu input before trying again. Never infer that a tile or warp is reachable from remembered coordinates alone; recheck the live grid and connector evidence.
