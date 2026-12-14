# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons
- written by: evolved

## Directive

Find a verified route from the current position to the next connector that advances the active objective. Use fresh map/state evidence, avoid already tested dead ends, and report confirmed progress or the specific blocker.

## Returns when

Signal completion when the destination is reached, a transition or unexpected obstacle requires replanning, or no confirmed route remains; report the current position and the unresolved route question.

## Instructions

Navigate using fresh game state and map data. Plan routes to reachable, explicit coordinates or confirmed connectors; verify movement results before extending a route. Distinguish ordinary floor from ledges and blocked transitions: if an edge fails, record it and do not retry it unchanged. Prefer a route to a known connector over exploratory movement when the objective requires a map transition. Do not claim objective progress until the destination map or objective state confirms it. Never run a skill using a guessed ID; use only an exact skill ID returned by the skill registry.
