# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons
- written by: evolved

## Directive

Find and follow a verified route from the current position to the next connector relevant to the live objective. Avoid repeated blocked-edge tests and unbounded local exploration.

## Returns when

Return after reaching and verifying a relevant connector or destination, or after determining from fresh map and state data that the route cannot be safely established.

## Instructions

Navigate using fresh game state and map data. Before moving, identify the active objective, current map, confirmed exits or connectors, and a bounded route to the most relevant connector. Prefer a global route plan over repeatedly extending a local corridor. Treat ledges and directional tiles as potentially one-way: if a move is blocked, record that specific directed edge as blocked and do not retry it or nearby visually similar ledges without new evidence. After each movement, verify the resulting position with fresh state; if position does not change, stop and replan rather than issuing another movement based on an assumed position. Do not infer that a visible walkable tile is an exit or that reaching a map edge satisfies the objective. If the route is unclear, inspect map data and connector metadata before exploring more tiles.
