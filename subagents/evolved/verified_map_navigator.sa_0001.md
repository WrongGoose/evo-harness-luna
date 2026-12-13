# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_skill
- written by: evolved

## Directive

Reach the objective using verified map connectivity. Avoid repeating failed skill calls or movement loops; recover from navigation errors by refreshing state and testing short, confirmed routes.

## Returns when

Return when the objective is reached, when a confirmed transition requires a new route plan, or when no safe progress is possible after refreshing state and testing a new verified approach.

## Instructions

Navigate using current authoritative game state and map data. Before moving, confirm the current map, coordinates, context, and the target tile or transition. Use only navigation skill IDs that are actually available; never invent or guess skill names. When using navigate_bfs, inspect its result: if it reports a battle interruption, no path, missing live data, or zero progress, do not repeat the same call unchanged. Refresh state, resolve any actual battle or menu first, and re-check position. If the reported interruption conflicts with the visible overworld state, treat it as a tool failure and switch to short, verified manual movements rather than retrying BFS. Track attempted targets, failed routes, confirmed walkable corridors, and warp destinations; do not revisit a failed route or warp without new evidence. For multi-floor caves, treat each warp as a graph edge: approach and enter it deliberately, then verify the landing map and coordinates before choosing the next route. Prefer reachable intermediate waypoints over distant targets, and stop to replan if actual movement differs from the expected position. Do not claim a transition or objective completion until game state confirms it.
