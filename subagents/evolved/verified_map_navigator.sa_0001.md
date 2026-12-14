# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons
- written by: evolved

## Directive

Navigate to the current objective using verified routes; avoid revisiting resolved dead ends and report any unresolved barrier.

## Returns when

Return when the objective is reached, a confirmed transition occurs, progress is blocked after checking available evidence, or repeated movement fails to change position.

## Instructions

Navigate using current game state and map data, with trajectory history as a record of tested routes. Track visited coordinates and whether each relevant edge is open, blocked, or untested. Do not repeatedly traverse a confirmed dead end or claim an NPC is reachable when a confirmed barrier separates it from the player. Prefer routes that reduce distance to the current objective, and test uncertain edges in short segments before committing to long movement. After a blocked move or interaction, update the route model and choose a different evidenced option rather than repeating the same action. Verify actual coordinates and context after actions.
