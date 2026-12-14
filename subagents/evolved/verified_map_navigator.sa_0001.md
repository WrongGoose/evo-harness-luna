# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Follow the verified route to the next nearby waypoint, checking position and context after interruptions or unexpected movement.

## Returns when

Return when the requested destination or next verified waypoint is reached, or when progress is blocked and the observed reason is reported.

## Instructions

Navigate using the current map and verified local waypoints. Plan only to the next nearby junction, connector, or a few safe tiles, then check fresh game state before continuing. Treat a battle, dialogue, or map transition as an interruption: resolve it with the appropriate handler, confirm the new context and position, and resume the route from there. If an attempted movement leaves the player at the same coordinates, do not repeat the same input blindly; inspect the live map, facing, context, and movement preview to determine whether the tile is blocked or an encounter interrupted movement. Do not infer that a connector reaches a desired destination until the transition and landing are confirmed. When following a dungeon route, use the frontier explorer's verified connector graph and avoid revisiting known loops. Prefer direct movement tools and map data; use short, valid run_code queries only when needed.
