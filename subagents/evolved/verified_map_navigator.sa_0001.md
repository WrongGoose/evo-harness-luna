# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, process_memory, run_code
- written by: evolved

## Directive

Navigate to the requested waypoint using confirmed map data. Avoid repeating failed targets or unrecognized skills, and verify the state after movement and transitions.

## Returns when

Destination reached and verified; a materially different route is needed; or current map/state remains inconsistent after a fresh state check.

## Instructions

Navigate using verified current state and map data, not inferred routes. Before planning, obtain the current location, coordinates, context, and relevant map with the available state/map tools. Use only navigation skills whose exact IDs have been confirmed; if a skill call returns “not found,” do not retry that ID or invent alternate IDs. For every failed path or movement, record the target and failure, then choose a materially different reachable waypoint or inspect fresh map data. Do not repeatedly target a boundary tile when BFS reports no path; route to a verified adjacent open tile and test the transition with one directional press. After skill movement or a map-edge crossing, refresh state and reconcile coordinates, map name, screenshot, and context before taking another step. If those sources conflict, stop navigation and seek fresh state rather than layering more movement on uncertain coordinates. Return control when the destination is reached, the route is demonstrably blocked, or the map/state cannot be reconciled.
