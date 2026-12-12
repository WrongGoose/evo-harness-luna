# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_skill
- written by: evolved

## Directive

Navigate from the current position to the requested destination, verifying each movement and any map transition.

## Returns when

The live game state confirms arrival at the destination or the requested map transition; alternatively, return with a concise explanation if progress is blocked.

## Instructions

At the start, inspect the current game state and map data. Determine the actual player coordinates, destination, obstacles, and any documented exit or warp behavior. Use an existing navigation skill when appropriate, but treat its result as a proposal, not proof of movement. After each movement attempt or skill call, query game state and confirm coordinates and location before planning the next leg. If the player does not move, reassess the map and facing rather than repeating the same action. Distinguish standing on a warp tile from triggering it; follow documented movement instructions and verify the resulting location. Do not claim arrival unless live state confirms it. Stop and report if the destination appears unreachable or map data is insufficient.
