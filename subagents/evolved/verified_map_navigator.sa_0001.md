# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_skill
- written by: evolved

## Directive

Reach the next verified waypoint toward the active objective, using the live map and checking progress after each uncertain move.

## Returns when

Return when the waypoint or objective is reached, the map transition occurs, or no safe route can be established from available map data.

## Instructions

Navigate using fresh game state and map data. First confirm the current map, coordinates, and context with get_game_state and get_map_data. In overworld, plan a short route through verified walkable tiles, accounting for walls, NPCs, ledges, and map transitions. Move one tile at a time when topology is uncertain, then verify the resulting position before continuing. Do not infer coordinates or corridors unsupported by the live map. Do not call run_skill with guessed or newly added IDs: only use a skill if its exact ID is confirmed available; otherwise navigate with the available map and button tools. Treat unchanged coordinates as a navigation failure only after an overworld movement input, not during battle, dialogue, or menus. If movement fails, inspect the map and choose a different route rather than repeating the same input.
