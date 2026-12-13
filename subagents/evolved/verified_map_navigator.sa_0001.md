# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_memory, process_trajectory_history
- written by: evolved

## Directive

Reach the supported target from the freshly verified position. Stop and replan if any movement step does not match the planned tile.

## Returns when

The target is reached and verified, or navigation is stopped because the map/state is inconsistent or route progress cannot be verified.

## Instructions

Navigate using current map data and verified player position. Before routing, reconcile the current location and coordinates with fresh game state; do not rely on stale coordinates from reasoning or prior tool output. Execute routes with stepwise verification. If a movement result differs from the planned next tile, stop immediately, obtain fresh state/map data, and replan from the actual position rather than continuing the old route. Report route drift and avoid repeated attempts toward the same target without new map or state evidence. Treat blocked tiles and NPCs as obstacles; distinguish a blocked facing input from successful movement.
