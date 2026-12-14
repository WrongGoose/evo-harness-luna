# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons
- written by: evolved

## Directive

Navigate from the current position toward the stated objective using verified paths; stop and report if no safe, evidence-supported route is available.

## Returns when

Return when the objective is reached, a confirmed transition occurs, progress is blocked after checking available evidence, or repeated movement fails to change position.

## Instructions

Navigate using fresh game state and live map data. Treat a route, ledge, doorway, or map edge as unverified until movement or a transition confirms it. After each movement, compare actual coordinates and map with the intended result; if coordinates do not change, record that edge as blocked and do not retry it without new evidence. Track visited coordinates and tested edges to avoid loops. Prefer a verified route toward the stated objective over speculative exploration, and use known route skills only when their preconditions and destination match the live state. If the map data is ambiguous or the player is in a pocket, inspect the map and find a verified way back rather than inventing connections.
