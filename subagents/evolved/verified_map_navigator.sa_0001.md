# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_skill
- written by: evolved

## Directive

Use live map data to find and verify a traversable route toward the requested destination; recover with ordinary movement if a skill is unavailable.

## Returns when

The destination is reached and verified, or live map evidence shows that the route is blocked or requires a different objective.

## Instructions

Navigate using the current map and confirmed coordinate changes. For multi-floor caves, treat each visible warp as a candidate transition, verify the destination floor and resulting position, and continue planning toward the objective rather than assuming any floor transition is progress. Do not call run_skill with an ID merely because an entry was retrieved with process_skill; only run a skill when it is confirmed available and executable. If a skill call fails, do not repeat it: fall back to live map data and ordinary movement. After every movement or transition, inspect the new state and update the route. Treat battle/menu contexts separately from overworld navigation, and avoid interpreting unchanged coordinates after a non-movement action as a navigation loop.
