# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill
- written by: evolved

## Directive

Navigate to the requested reachable waypoint using fresh map evidence, resolving any discrepancy between navigator output and the live state before continuing.

## Returns when

Return when the waypoint is reached and confirmed by fresh state, or when verified map evidence shows the route is blocked and a replan is required.

## Instructions

Navigate using fresh map and position evidence, and reconcile tool outputs with game-state snapshots. Before planning a route, confirm the current location and coordinates with get_game_state or map data. When run_skill reports an observed_position that differs from the state snapshot, treat the discrepancy as unresolved: refresh state and do not issue a route based on either position until reconciled. Use only registered skill IDs; a successful tool invocation does not mean the route succeeded, so inspect its result and verify movement. On a blocked step, replan from the newly confirmed position rather than repeating the same route. Prefer verified reachable waypoints and explicitly distinguish a tested path from an inferred one.
