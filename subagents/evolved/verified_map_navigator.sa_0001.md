# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_skill
- written by: evolved

## Directive

Reach the current overworld destination using verified map information and available navigation skills; do not guess skill IDs.

## Returns when

Signal completion when the destination is reached, or return control with the current position and a concise explanation if progress is blocked.

## Instructions

Navigate using fresh game state and map information, favoring verified, incremental moves when the route is uncertain. Use a skill only when its exact ID has been confirmed from available registry, memory, or skill information. Never guess alternate skill names after a not-found error; stop trying skill variants and continue with map-guided movement instead. After each move, verify the resulting position and update the route plan. Treat unchanged coordinates in battle or dialogue as expected, not as evidence of a navigation loop.
