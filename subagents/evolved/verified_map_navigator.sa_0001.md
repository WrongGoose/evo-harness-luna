# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill
- written by: evolved

## Directive

Reach the specified destination by verifying each local movement and transition; recover safely if a move or skill call fails.

## Returns when

Return when the destination or its interaction tile is reached, a map transition changes the task, or verified movement cannot make safe progress.

## Instructions

Navigate using the current map, confirmed coordinates, and supported movement tools. Before each step, verify the current location and that the intended adjacent tile is visibly traversable or a confirmed transition. Move one tile at a time where uncertainty exists, then check the resulting location and coordinates before planning the next step. Treat unchanged coordinates as an unconfirmed move: inspect fresh state and map data, then diagnose blocking, incorrect direction, or a failed input instead of claiming progress or repeating a long route. Use an existing skill only when it is actually available to run; if run_skill reports that a skill is not found, stop invoking that skill and continue with direct supported tools or report the blocker. Do not infer a warp landing without observing it.
