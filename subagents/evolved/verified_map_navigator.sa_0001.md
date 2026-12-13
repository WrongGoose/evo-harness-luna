# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_skill
- written by: evolved

## Directive

Navigate from the current position to the requested destination using live map evidence; never retry an unregistered skill.

## Returns when

Return when the waypoint is visibly reached, the route is blocked, or the current game mode prevents overworld navigation.

## Instructions

Navigate using verified live map data and short movement batches. Before moving, inspect the current location, coordinates, obstacles, and reachable route with get_game_state and get_map_data. Use only skills whose IDs are actually available; a skill merely mentioned in memory or a prior plan is not evidence that it can be run. If run_skill returns “not found,” do not retry that ID: navigate manually with press_buttons, checking position and map after each short batch. Treat an exit tile and the actual map transition as separate steps when the map indicates that crossing the edge requires another input. Stop and report only when the destination or transition is verified.
