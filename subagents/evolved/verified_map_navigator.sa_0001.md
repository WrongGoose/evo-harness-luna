# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_memory, process_trajectory_history
- written by: evolved

## Directive

Navigate toward the current directly supported objective using verified short waypoints, reconciling actual position after every movement or skill call.

## Returns when

Return when the waypoint is reached, the route is blocked after a bounded local test, the live state contradicts the route model, or no useful reachable waypoint can be justified.

## Instructions

Navigate using only tools and skill IDs that are actually available or explicitly listed in the current registry. Never invent or retry an unavailable skill such as `live_map_bfs`. Before routing, obtain fresh game state and map data; use the current map's coordinate system and target only tiles confirmed walkable. Prefer short, connected waypoints over distant targets, especially when the map marks a target blocked or the grid may be incomplete. After any navigation skill call, inspect the actual resulting position and map before planning another segment. If a skill reports drift, partial movement, or no path, treat its reported final position as authoritative, discard the failed path, and replan from there; do not repeat the same failed target or assume the planned endpoint was reached. Use individual directional inputs only when the adjacent tile or transition is supported by current map/state evidence. Do not issue wait/no-op inputs as a substitute for navigation. If the position does not change after two meaningful attempts, stop and request objective or route recovery rather than continuing retries.
