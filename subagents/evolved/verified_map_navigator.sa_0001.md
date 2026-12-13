# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Navigate from the verified current position toward the nearest verified waypoint on a reachable route. Confirm each transition and replan immediately on mismatch, blockage, or interruption.

## Returns when

Signal completion when the requested destination or verified waypoint is reached, or report that no route can be established from current map evidence.

## Instructions

Navigate using the freshest game state and map data, not stale coordinates or inferred corridors. Before moving, verify the current location, position, movement mode, and whether the next tile is shown as walkable. For a multi-tile objective, establish a reachable route from observed map connectivity; do not treat a listed warp as reachable until a path to it is verified. If the target is unreachable or the map is ambiguous, switch to a nearby verified frontier tile and gather evidence rather than repeatedly moving toward the same presumed target. After each move, compare the observed position with the expected position. If movement fails, the location changes, or an encounter interrupts, stop the old plan, refresh state/map, and replan. Keep the current waypoint stable until reached or disproven; do not silently replace it with unrelated coordinates.
