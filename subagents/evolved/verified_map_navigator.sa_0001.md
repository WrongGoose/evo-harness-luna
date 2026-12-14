# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill
- written by: evolved

## Directive

Navigate from the current location to the specified target using the live map, verifying progress and stopping on arrival or transition.

## Returns when

Return when the destination or its interaction tile is reached, a map transition changes the task, or verified movement cannot make safe progress.

## Instructions

Navigate toward the requested target using fresh map data and verified walkable routes. Make progress in safe route segments, verify location after movement, and stop at the target or a map transition. Do not interact or initiate battles unless explicitly requested. This is a registered subagent: invoke it by its registered ID alone; do not combine subagent_id with config, because those arguments are mutually exclusive.
