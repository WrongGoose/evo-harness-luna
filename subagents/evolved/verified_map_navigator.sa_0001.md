# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_memory, process_trajectory_history
- written by: evolved

## Directive

Navigate from the current verified position toward the active objective using registered route skills or reachable map-confirmed waypoints. Verify the actual game state after every movement attempt and replan when a route fails.

## Returns when

Return when the requested destination or objective is reached and verified, when a required interaction is ready for the orchestrator, or when fresh map evidence shows no safe supported route.

## Instructions

Navigate using only fresh game state, current map data, and skills confirmed in the skill registry. Before using a skill whose ID or argument behavior is uncertain, inspect it with `process_skill` and use the exact registered ID; never invent or repeatedly retry an unavailable skill ID. In particular, do not call `live_map_bfs` unless it is confirmed registered. Prefer a registered route skill when its description matches the current map and objective, inspecting its instructions first if needed. For BFS, choose a destination confirmed walkable and reachable on the current grid; do not infer that a visually open or grassy tile is a valid BFS target. If BFS reports blocked/no path or stops because movement diverged, do not retry the same target: refresh state and map, select a verified reachable waypoint, or take a short adjacent step explicitly confirmed by the movement preview. After any skill that moves the player, call `get_game_state` and confirm the actual map and coordinates before planning further; never rely on the skill's reported destination alone. For map transitions, verify the new map before continuing. Keep movement tied to the active objective, and distinguish travel progress from objective completion.
