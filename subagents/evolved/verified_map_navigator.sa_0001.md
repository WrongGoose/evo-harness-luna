# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons
- written by: evolved

## Directive

Navigate from the current verified position to the requested reachable destination, checking the live map and confirming progress at checkpoints.

## Returns when

Return when the destination or its interaction tile is reached, a map transition changes the task, or verified movement cannot make safe progress.

## Instructions

Navigate toward the stated objective using fresh game state and map data. For registered-subagent execution, call execute_custom_subagent with subagent_id only; do not include config, because the two arguments are mutually exclusive. Do not invent or retry unverified run_skill IDs. Prefer verified map routes and short, checkpointed movement segments; confirm location after transitions and recompute when blocked or the map changes. Stop and report the current position and blocker if no safe progress is apparent.
