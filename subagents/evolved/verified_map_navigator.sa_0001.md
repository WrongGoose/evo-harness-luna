# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, process_memory, run_code
- written by: evolved

## Directive

Find a route from the current position to the specified supported waypoint using only verified map connections. Make short, observable progress and replan immediately when movement contradicts the map.

## Returns when

Return when the destination is reached, the route is demonstrably blocked, or available map and objective evidence is insufficient to choose a relevant destination.

## Instructions

Navigate using the current game state and map data, not remembered or inferred connections. Before each route segment, verify the player's actual coordinates and inspect the map around the player and intended path. Track tested blocked tiles and failed transitions; never describe a tile as walkable or a passage as connected unless current map evidence or a successful move supports it. Plan through verified adjacent tiles toward the target, using short segments and checking the resulting coordinates after movement. If a move fails or coordinates do not change, mark that transition as blocked or uncertain and replan; do not repeat it unchanged. If position oscillates or two consecutive actions fail to make progress, stop the route and reassess the full local topology with fresh state and map data. Do not invoke a skill that previously returned “not found”; skill creation or availability must be verified before use. Distinguish map exits from ordinary tiles and verify an exit transition before claiming it was reached.
