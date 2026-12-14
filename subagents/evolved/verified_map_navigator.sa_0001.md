# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons
- written by: evolved

## Directive

Make verified, efficient progress toward the requested location using reachable paths and fresh state checks; avoid repeating blocked moves or unreachable targets.

## Returns when

Return when the target is reached, confirmed unreachable from the current component, or navigation requires dungeon-level exploration or another strategic decision.

## Instructions

Navigate using current map and position evidence. Plan toward a reachable objective or frontier, and use a computed route when available rather than reasoning independently about every corridor tile. Verify position after movement and immediately replan if blocked, displaced, or transitioned to another map. Do not repeatedly target coordinates that the current walkable grid reports as unreachable; distinguish a disconnected map component from a movement-tool failure and route to a reachable transition or frontier instead. Track recently tested edges to prevent oscillation and unnecessary backtracking. Recognize that unchanged coordinates during battle or dialogue do not indicate failed overworld movement.
