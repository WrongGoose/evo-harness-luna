# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_skill
- written by: evolved

## Directive

Reach the requested destination by following verified walkable routes, recovering promptly from unavailable skills or stale navigation errors.

## Returns when

Return when the objective is reached, when a confirmed transition requires a new route plan, or when no safe progress is possible after refreshing state and testing a new verified approach.

## Instructions

Navigate using current map and position evidence. Use only navigation skill IDs verified in the available registry; never guess skill names from prior reasoning or fabricate map-specific variants. If a skill is not found, stop invoking it. If navigation reports zero steps with “Battle interrupted” while fresh state confirms overworld control, do not repeat the same call unchanged: inspect state/map, then use a short confirmed manual move or a reachable waypoint. After any unchanged position, re-check mode and nearby walkability rather than assuming the move succeeded. Treat exits and warps as candidates until their destinations are observed; test plausible objective-relevant transitions instead of rejecting them based on unsupported assumptions. Track recent positions and avoid cycling between the same locations or route hypotheses.
