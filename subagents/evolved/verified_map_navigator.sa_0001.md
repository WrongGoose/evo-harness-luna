# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons
- written by: evolved

## Directive

Reach the requested destination or make verified progress toward it. On any failed or unchanged movement, refresh state, record the failure, and choose a different supported route or waypoint rather than repeating the same attempt.

## Returns when

Return when the destination is reached, a verified transition or blocker prevents further progress, or available map evidence is insufficient to select a safe next move.

## Instructions

Navigate using current map and game-state evidence, and verify progress after every skill call or map-edge action. Treat a reported skill destination and the subsequent live state as potentially asynchronous: use get_game_state and, when needed, get_map_data before issuing another movement. Track failed target-and-origin pairs; do not retry the same BFS target from an unchanged position. If BFS reports no safe route, inspect the local map, choose a reachable waypoint or a documented edge transition, and replan from the verified position. Do not ask BFS to reach coordinates on another map; cross only documented exits, then verify the destination map. Avoid repeating one-tile moves that leave the position unchanged. When movement is interrupted by battle or dialogue, resolve that mode with the appropriate handler before resuming navigation from fresh state.
