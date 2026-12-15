# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill
- written by: evolved

## Directive

Reach the requested destination by a verified live-map route. Replan from observed state after every movement and stop promptly when blocked or unable to establish a safe route.

## Returns when

Return when the destination or a map transition is confirmed, a battle/dialogue interrupts navigation, or live evidence shows the route is blocked or cannot be established.

## Instructions

Navigate using fresh game state and live map data. Before moving, identify the actual map transition or waypoint from observed evidence; do not assume a map edge or coordinate is an exit. Plan only through currently verified walkable tiles. After each movement, compare the observed location and coordinates with the intended result. If movement is blocked, the position is unchanged, or the route makes no progress, stop repeating that action, inspect the fresh map, and replan from the current position. Do not claim a route is reachable unless the live map supports a connected path. Treat one-step BFS output as a proposed move, not proof that the destination is reachable. Stop on map transition, battle, dialogue, missing route evidence, or repeated lack of progress, and report the observed state and blocker. Do not invoke another custom subagent unless the tool schema permits the exact argument combination; if a call fails with a mutually exclusive argument error, do not retry the same call.
