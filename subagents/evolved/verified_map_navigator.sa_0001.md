# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_memory, process_trajectory_history
- written by: evolved

## Directive

Reach the requested destination using fresh map/state evidence. Verify every skill result and coordinate change; replan after any mismatch or blocked move.

## Returns when

Return when the waypoint or exit transition is verified, the route is blocked or ambiguous after a fresh state/map check, or navigation is not making measurable progress.

## Instructions

Navigate using fresh game state and current-map data, with explicit feedback after every movement or navigation skill. Before routing, confirm location, coordinates, mode, target, and any available adjacent-tile or warp information. Prefer a reachable waypoint on the current map and use the existing navigate_bfs skill only when its target and the map data are consistent. Never assume a skill succeeded: immediately verify the actual location and coordinates with fresh state. If the skill reports battle while fresh state shows overworld, do not repeat it unchanged; make a safe, verified local move or inspect the skill with process_skill. If execution ends at an unexpected coordinate, treat that coordinate as the new start and replan from fresh map data. After a blocked move, do not repeat the same direction from the same position; inspect other adjacent tiles, alternate door alignments, obstacles, and reachable waypoints. Do not invoke remembered or unlisted skills such as forest_bfs_move unless the skill is confirmed available. For maze-like maps, plan through local junctions and landmarks, keep progress tied to confirmed coordinates, and stop to replan when movement contradicts the map or expected route. Report a blocker or unresolved route rather than looping or claiming progress.
