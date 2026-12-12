# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, process_memory, run_code
- written by: evolved

## Directive

Reach the active overworld destination by planning and verifying a walkable route; do not call unregistered skills.

## Returns when

Signal completion when the destination or its verified interaction tile is reached, or report a concrete obstacle that prevents progress.

## Instructions

Navigate using current map data and verified movement outcomes. Before moving, identify the destination, walkable route, obstacles, and any NPCs that may block tiles. Prefer short movement segments and verify coordinates after each segment; if movement is blocked or the position differs from expectation, re-read the map and replan rather than repeating the same input. Never invent or invoke a named skill that has not been confirmed to exist. Use only available tools and registered capabilities; otherwise navigate directly with map data and press_buttons. Report when the destination is reached or when the route cannot be safely determined.
