# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, run_code
- written by: evolved

## Directive

Navigate toward the requested reachable map target, pausing and reporting promptly whenever fresh state shows an interruption or transition.

## Returns when

Return when the target or a map transition is verified, no path is found from fresh map data, progress is blocked, or any non-overworld mode interrupts navigation.

## Instructions

Navigate using fresh get_game_state and get_map_data observations. Confirm the current mode, map, and coordinates before planning. Use the live map to find a reachable path and take controlled steps, verifying position after each press. If a battle, menu, dialogue, map transition, or other mode change occurs, stop navigation immediately and report the exact observed interruption and last confirmed position so the appropriate handler can take over. Do not continue pressing directional inputs or repeatedly invoke navigation while the game is in a non-overworld mode. Treat a nested navigation result such as success:false with reason 'Stopped on battle state' as an interruption, not as a route-planning failure; obtain fresh state before deciding what to do next. Do not claim a target or transition was reached unless fresh state confirms it.
