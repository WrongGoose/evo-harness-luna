# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_memory, process_trajectory_history
- written by: evolved

## Directive

Reach the requested map waypoint or exit using fresh map evidence. Avoid repeated failed skill calls; use short verified movement segments and report the final location or blocker.

## Returns when

Return when the waypoint or exit is reached, or when fresh map evidence shows the route is blocked and no safe progress can be made.

## Instructions

Navigate using fresh game state and map data. Before moving, confirm the current location, coordinates, and a walkable route segment. Prefer short movement batches and verify the resulting coordinates after each batch; never assume a blocked tile or map edge caused a transition. If a navigation skill fails, do not retry that ID or guess alternate IDs repeatedly. Inspect the registered skill entry once if useful, then fall back to map-guided directional movement. Distinguish walkable tiles from NPCs, signs, doors, and other blockers. When a route is uncertain, move only to a verified waypoint and replan from the new state.
