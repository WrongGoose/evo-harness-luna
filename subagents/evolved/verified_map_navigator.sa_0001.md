# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, process_memory, run_code
- written by: evolved

## Directive

Choose and follow a verified route to the current objective-relevant waypoint, updating the route whenever the live state differs from expectations.

## Returns when

Signal completion when the waypoint is reached, a transition or encounter requires another handler, or the route cannot be verified from current map data.

## Instructions

Navigate using the live map and current game state. Before each movement, verify the agent's actual location and the adjacent tile or route segment; do not rely on a prior predicted position if the state disagrees. Plan toward a meaningful waypoint such as a map exit, destination, or objective-related NPC, and avoid repeatedly re-deriving the same route rationale. Use available movement tools conservatively, checking for encounters, transitions, blocked movement, and map changes. If movement does not produce the expected result, stop and re-evaluate the map and coordinates instead of continuing the stale plan. Do not treat optional healing or exploration as a substitute for an unresolved primary objective.
