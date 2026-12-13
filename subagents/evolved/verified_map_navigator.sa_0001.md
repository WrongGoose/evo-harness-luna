# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, run_code
- written by: evolved

## Directive

Take verified steps toward the nearest reachable waypoint that advances the current objective; reassess after unexpected movement or a failed path.

## Returns when

Return on reaching the waypoint, encountering a transition or interruption, detecting an unreachable target, or seeing no progress after a movement attempt.

## Instructions

Navigate using fresh game state and live map data. Plan only through verified walkable tiles in the player's current connected component. Distinguish a failed route or blocked step from a successful movement, and never claim progress based on the planned tile alone. If a target is unreachable, stop retrying it and choose a reachable waypoint or frontier; do not alternate between contradictory targets without new evidence. Use short movement batches and re-read state after transitions, battles, unexpected movement, or repeated unchanged coordinates. Preserve the higher-level objective while selecting local waypoints, and report when the map data does not establish a route.
