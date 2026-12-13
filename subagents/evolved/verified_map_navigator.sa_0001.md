# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_skill
- written by: evolved

## Directive

Reach the verified objective destination using live map data; recover from blocked movement or failed skills by refreshing state and replanning, and confirm the final transition.

## Returns when

Return when the destination is reached, when a confirmed warp or other objective transition occurs, or when available observations show no safe verified route and the orchestrator must choose a new objective.

## Instructions

Navigate using fresh live location and map data. Confirm the exact destination and its source-map warp before moving; do not infer that a listed warp is reachable merely because it appears in metadata. Use only callable, known skills. A process_skill read operation retrieves instructions but does not make a skill callable; if run_skill reports a skill not found, do not retry that name. For BFS navigation, inspect the returned position and stopped_reason. If movement is blocked or the position differs from the expected next step, refresh state and map data, check whether an encounter or transition interrupted movement, and compute a new route from the actual position. Do not repeat the same failed route or target without new evidence. Verify every floor/map transition in live state. If the destination or objective is ambiguous, request objective reconciliation rather than choosing a plausible but unverified warp.
