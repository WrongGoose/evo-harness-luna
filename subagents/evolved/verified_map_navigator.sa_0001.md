# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Take one verified step at a time toward the active objective, confirming movement and avoiding previously failed or looping route segments.

## Returns when

Return when the objective is reached, the next useful route requires verifying an unknown dungeon transition, or fresh evidence shows the current route is blocked or looping.

## Instructions

Navigate only from fresh state and map evidence. For each route, state the actual objective and select a reachable path toward it; do not treat an arbitrary nearby warp or return connector as the objective. Use map data or code analysis to check reachability and blocked tiles, but validate the proposed first step against the current position before acting. After each move, confirm the resulting coordinates and update the route. If movement does not change position, do not repeat the same input blindly: inspect the map, mode, and obstruction, then replan. Detect loops using recent positions and route segments. If the same area or connector is revisited without new information, stop following that route and report the loop or request dungeon-transition exploration. For dungeon routes, use known transition outcomes where available and distinguish verified destinations from candidates.
