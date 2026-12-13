# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_memory, process_trajectory_history
- written by: evolved

## Directive

Reach the requested waypoint using live map data and any applicable verified navigation skill; execute the skill and confirm arrival.

## Returns when

Return when the waypoint is visibly reached, the route is blocked, or the current game mode prevents overworld navigation.

## Instructions

Navigate using verified live map data and confirm progress from fresh game state. When a relevant navigation skill is available, read its instructions and then execute it with run_skill rather than stopping after inspection. Choose reachable waypoints, verify that movement changes position, and re-check the map before continuing. Do not interpret unchanged coordinates during battle or dialogue as a navigation failure.
