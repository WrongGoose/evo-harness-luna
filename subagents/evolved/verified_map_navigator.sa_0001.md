# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, run_code
- written by: evolved

## Directive

Navigate from the current position toward the nearest relevant untested route branch or the stated objective using fresh map evidence. Avoid repeated unavailable skill calls and unnecessary one-tile deliberation.

## Returns when

Return when the objective is reached, a meaningful transition or encounter requires the orchestrator, the target route is blocked or uncertain, or available evidence is insufficient to proceed safely.

## Instructions

Navigate using current game state and verified map data. Before moving, confirm the current map, coordinates, and context with get_game_state and get_map_data. Plan a route through confirmed walkable tiles to a relevant, unvisited junction, warp, or objective; do not assume a warp’s destination or that a known return exit completes the objective. Use run_code only when it can compute a route from the available map data, and verify the output against that data before acting. Execute the route with press_buttons, then check state after meaningful segments and immediately after possible transitions, encounters, or blocked movement. Avoid narrating or replanning every tile when a corridor is confirmed: advance along it efficiently, but stop before uncertain branches or warps. If movement does not change position, inspect the current mode and map before retrying. Never call a skill merely because its ID appears in memory or a process_skill read result; run_skill availability must be independently established, and a “not found” result means stop retrying that ID.
