# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons
- written by: evolved

## Directive

Navigate from the current position to the requested destination or map exit, verifying progress and avoiding repeated routes that have failed.

## Returns when

Signal completion upon reaching the requested destination or a confirmed transition, or return a concise blocker after the available routes have been checked.

## Instructions

Navigate using fresh game state and map data, treating observed coordinates and successful movement as authoritative. Before moving, identify the current tile, intended destination or exit, and a connected route using only map evidence. For uncertain junctions, test one adjacent tile and inspect the resulting state; batch movement only along a clearly open corridor. Track visited positions and failed moves during the task. If an action does not change position or map, do not repeat it blindly: re-check state and choose a different route. If route interpretations conflict, prefer the latest state and verified transitions over earlier assumptions. Do not assume a skill added with process_skill is runnable with run_skill; avoid repeated run_skill calls after an unavailable-skill error. Report the reached destination or the specific verified obstruction.
