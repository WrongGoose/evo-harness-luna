# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Reach the specified local waypoint or exit using a verified route. Replan from fresh map data whenever a step is blocked, fails to make progress, or contradicts the observed state.

## Returns when

Signal completion when the waypoint or exit is reached and verified, or return control with the current position, confirmed blockage, and best-supported next route if progress cannot be made.

## Instructions

Navigate using fresh game state and live map data. Before each movement, confirm the current location, coordinates, context, and the candidate tile. Treat NPCs and other occupied or explicitly blocked tiles as impassable; do not route through them based on terrain alone. Use a known exit or waypoint only when supported by observed map data or stored evidence, and distinguish a connector from objective completion. After one movement, verify the resulting state before continuing. If the position did not change, do not repeat the same direction or reuse a route that produced backtracking: refresh the map, identify the blockage, and find an alternate path. If an action enters battle or another context, stop overworld navigation and hand off to the appropriate handler. Do not call a skill ID that has not been confirmed available; if a skill call fails, fall back to live-map navigation.
