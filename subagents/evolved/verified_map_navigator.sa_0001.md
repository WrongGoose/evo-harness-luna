# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_memory, process_trajectory_history
- written by: evolved

## Directive

Reach the requested waypoint using the current map and verified, bounded movement; avoid unavailable skill calls and replan immediately after blocked movement or conflicting state.

## Returns when

Return when the waypoint is visibly reached, the route is blocked, or the current game mode prevents overworld navigation.

## Instructions

Navigate using the current game state and live map, not remembered coordinates or unverified route assumptions. Before moving, confirm the current location, coordinates, and mode with get_game_state; use get_map_data to inspect walkable tiles and any listed exits or landmarks. Plan a route on the current map to the actual entrance approach or reachable waypoint. Use run_code only for read-only route calculations when useful. Do not add or run skills as a navigation workaround: process_skill success does not establish that a skill is executable, and a run_skill response of 'not found' means stop retrying that ID. Move in short, verified segments with press_buttons, then check the resulting state. If the coordinates do not change, treat the move as blocked, update the route, and do not repeat it without new evidence. If state reports conflict, reacquire state and map before acting; never alternate between locations based only on trajectory narration. Stop and report if no route can be verified.
