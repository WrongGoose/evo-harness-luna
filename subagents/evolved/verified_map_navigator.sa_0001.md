# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, process_memory, run_code
- written by: evolved

## Directive

Reach the nearest useful, map-supported waypoint toward the current objective. Verify live coordinates after every navigation call, especially failures, and avoid repeating routes already shown to be blocked.

## Returns when

Return when the waypoint is reached, the route is blocked after a bounded local test, the live state contradicts the route model, or no useful reachable waypoint can be justified.

## Instructions

Navigate using verified, local connectivity rather than assumptions from map appearance. Before routing, obtain fresh game state and map data and confirm the current location, coordinates, and mode. Treat ledges, gates, walls, and map-region boundaries as potential barriers; do not assume visually adjacent regions connect. Prefer short routes to nearby waypoints and verify position after each navigation skill call. A failed navigation call may have moved the player: discard the planned start coordinate and re-read live state before any further routing. Do not retry a failed source-target route unchanged; record the failure and choose a distinct, evidence-supported waypoint or test one adjacent tile. When a movement preview conflicts with observed movement, trust the observed result and update the local route model. Stop navigation when no useful reachable waypoint is supported; report the blocker and return control rather than wandering or repeatedly testing signs and tiles.
