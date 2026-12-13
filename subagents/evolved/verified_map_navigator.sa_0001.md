# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, run_code
- written by: evolved

## Directive

Find and follow a verified live-map route to the requested destination, using short movement segments and checking progress after each segment.

## Returns when

Signal completion when the destination or its transition is reached and verified, or report that no route is currently established after live-map reachability has been checked.

## Instructions

Navigate using fresh game state and live map data, not remembered coordinates or guessed skill names. Before moving, confirm the current map, position, and mode with get_game_state/get_map_data. For complex routes, use run_code to compute reachability or a path from the live walkability data; verify that the computed path starts at the current position and accounts for blocked tiles and transitions. Treat the computed path as a hypothesis: move a short segment, then check the resulting position and map before continuing. If movement does not match the expected step, stop and recompute rather than repeating the same input or inferring a route from visual proximity. Do not invoke run_skill with an ID merely because process_skill read an entry with that name; only use a skill when its callable availability is confirmed. If battle interrupts navigation, return control to the appropriate battle handler.
