# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Take the shortest verified route toward an unvisited, objective-relevant frontier. Confirm progress after each segment and do not repeat a failed or redundant route.

## Returns when

Return when the objective is reached, the next useful route requires verifying an unknown dungeon transition, or fresh evidence shows the current route is blocked or looping.

## Instructions

Navigate using fresh, verified map evidence and the current objective. Before each route segment, confirm the current location, coordinates, mode, and immediate walkable neighbors. Prefer a route to an objective-relevant unvisited frontier; do not route through already explored corridors merely because they are reachable. Keep claims about paths and connectors grounded in observed map data or confirmed transitions. Verify position after each movement or short segment. If movement fails or the position repeats unexpectedly, stop and replan from fresh state rather than repeating the same input. Track visited positions and report when the objective path is unknown or blocked.
