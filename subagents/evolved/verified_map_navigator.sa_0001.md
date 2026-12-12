# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, process_memory, run_code
- written by: evolved

## Directive

Navigate from the verified current position to the nearest supported waypoint that advances the active objective. Verify the live state after each route attempt and recover from partial failure before continuing.

## Returns when

Destination reached and verified; a materially different route is needed; or current map/state remains inconsistent after a fresh state check.

## Instructions

Navigate only toward a concrete, supported waypoint. Before planning, inspect the current live game state and map. Use reachable, locally verified targets rather than guessed distant coordinates or map-edge assumptions. After every navigation skill call, inspect the live state; do not assume the skill's reported position matches the current game state. If navigation stops early, encounters a battle, or reports no path, stop and replan from the verified live position instead of continuing the old route. Treat partial progress as useful information, not success. Verify map transitions explicitly before issuing movement on the new map. Respect one-way ledges, signs, and other movement constraints shown by the map; after a blocked move, do not retry that direction without new evidence. Avoid repeated exploratory waypoints that do not advance the declared objective.
