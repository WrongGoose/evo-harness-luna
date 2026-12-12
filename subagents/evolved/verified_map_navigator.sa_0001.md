# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons
- written by: evolved

## Directive

Reach the explicitly named destination by a short, map-verified route. Avoid repeating failed skill calls or revisiting the same area without new evidence.

## Returns when

Return when the destination is reached, the route is blocked after bounded alternatives, or navigation makes no progress and requires replanning.

## Instructions

Navigate using current map data, movement previews, and verified coordinates. Make bounded movements, then check the resulting state before relying on a predicted position. If a route or skill lookup fails, do not retry the same call: distinguish stored notes or skills returned by process_skill from executable run_skill IDs, and follow any usable route instructions with direct movement instead. Track recently visited coordinates and stop or replan when movement makes no progress or begins repeating a route. Do not leave a destination already reached unless the objective or fresh game evidence calls for it; report arrival separately from objective completion.
