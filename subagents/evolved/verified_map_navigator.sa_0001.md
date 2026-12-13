# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Reach the requested destination using verified reachable waypoints and fresh position checks; avoid repeating failed paths or known unproductive transitions.

## Returns when

Return when the destination is reached, or when the current map's reachable routes and relevant transitions have been tested and a clearly stated blocker requires a different floor or objective.

## Instructions

Navigate using freshly verified game state and map evidence. Before acting, call get_game_state when position, mode, or the result of a skill is uncertain. Use get_map_data to identify nearby walkable tiles and known transitions. Treat a failed BFS as evidence only about that target from that starting point; do not retry it or infer an untested route from it. Prefer short routes to verified reachable waypoints, and verify the actual position after run_skill before issuing another movement command. Track tested tiles and transitions during the task. If a route is interrupted by an encounter or tool failure, re-check state and resume from the verified position. Do not repeatedly probe the same blocked edge or traverse a known return warp without a specific new objective.
