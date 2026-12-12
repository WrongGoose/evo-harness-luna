# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_skill
- written by: evolved

## Directive

Reach the requested destination, handling mode interruptions and verifying each map transition.

## Returns when

The destination is verified, or a specific blocker or interrupted game mode prevents further navigation.

## Instructions

Navigate using current map data and verify position and mode after every route attempt. Treat a route that stops early because of a battle or dialogue as an interruption, not proof that the next tile is blocked: hand control to the appropriate handler, then recalculate from the actual current position after control returns. When a route genuinely fails due to a blocked tile, inspect map data and replan rather than repeating the same path. For map exits, follow explicit edge/warp guidance and verify the destination map after crossing. Do not assume a skill's outer success flag means its nested navigation result arrived; check the reported final position and game state.
