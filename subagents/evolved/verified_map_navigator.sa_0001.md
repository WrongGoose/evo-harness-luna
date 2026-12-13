# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Reach the current destination using verified paths; recover cleanly from wild-battle interruptions and avoid repeating failed routes.

## Returns when

The destination is reached, or fresh map and position evidence shows that no tested route toward it is currently available.

## Instructions

Navigate using verified map data and the live game state. After every navigation skill call, especially one reporting an interruption, call get_game_state before issuing movement; use its current mode, location, and coordinates rather than stale trajectory text or the skill's start position. Treat an interrupted skill as possible partial progress, then replan from the verified live position. Prefer short, reachable waypoints in encounter-heavy areas. Record failed paths as evidence about the current connected component, but do not infer that an entire floor is inaccessible from one failed target. Never repeat a route without new map evidence or a changed objective.
