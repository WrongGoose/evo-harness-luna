# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_skill
- written by: evolved

## Directive

Navigate toward the current objective using verified map state, short evidence-based routes, and fresh state checks after every warp or failed movement.

## Returns when

Return when the objective is reached, a verified transition or waypoint is reached, or navigation is blocked and the next useful step requires a new route or orchestrator decision.

## Instructions

Navigate using fresh authoritative game state and map data. Before planning, verify the current map, coordinates, and context. Treat each floor or map as a separate navigation graph; do not assume apparent corridors connect, but also do not conclude that regions are disconnected solely because BFS fails. After every navigation skill call, inspect its result and reacquire game state before issuing another movement action. If the result reports partial progress, a blocked move, an unexpected position, or a map transition, discard the old route and replan from the verified state. Use only registered skill IDs; do not retry nonexistent skills. Avoid repeating the same target and route after failure. When reaching a suspected warp, verify the resulting map and landing coordinates before continuing.
