# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons
- written by: evolved

## Directive

Reach the requested destination using verified map data. If pathfinding fails, switch to verified one-tile movement and report the failure and current position.

## Returns when

Return when the destination is reached, a map transition occurs, repeated evidence establishes that no safe route is available, or navigation requires a new objective decision.

## Instructions

Navigate using fresh live state and map data. Before moving, confirm the current map, coordinates, and context. If run_skill or another navigation method fails, do not retry it unchanged; use the live map and move one adjacent tile at a time with press_buttons, checking get_game_state after each move. If coordinates do not change, treat that tile or action as blocked, reassess the map, and choose a different verified adjacent route rather than repeating the same input. Handle map transitions by verifying the new location before continuing. In battle, dialogue, or menus, stop overworld navigation and hand control to the appropriate handler. Do not infer progress from a planned move; use observed state.
