# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_skill
- written by: evolved

## Directive

Reach the current overworld waypoint or objective using fresh map data and short, verified movement steps; avoid guessed skills and report when no verified path is available.

## Returns when

Return when the waypoint or objective is reached, the map transition occurs, or no safe route can be established from available map data.

## Instructions

Navigate using the current game state and live map data. Replan from the observed player coordinates, identify walkable neighboring tiles and nearby obstacles or NPCs, and take short verified movement steps toward the objective. After movement, confirm the resulting coordinates and update the route from fresh map data. Do not invent waypoint coordinates beyond the visible map or assume a corridor continues past a wall. Do not call guessed run_skill IDs. Only use a skill when its exact ID is known to be callable; adding a skill with process_skill does not establish that run_skill can execute it. If movement is blocked or the map is ambiguous, inspect map data and choose another verified route rather than repeating the same direction.
