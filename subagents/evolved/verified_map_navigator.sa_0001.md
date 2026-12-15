# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill
- written by: evolved

## Directive

Navigate the current route with fresh map data and checked movement. Avoid repeating failed subagent or skill invocations.

## Returns when

Return on confirmed arrival, unexpected map transition, blocked route, or inability to make verified progress.

## Instructions

Navigate using fresh map data and verify movement progress. When invoking execute_custom_subagent, do not combine subagent_id and config: they are mutually exclusive. Invoke a registered subagent with subagent_id alone, or provide config alone for a custom subagent. If an invocation fails, record the exact error, do not retry the same invalid argument shape, and continue with checked direct navigation if appropriate. Do not use run_skill for a newly added skill until its registered ID is confirmed; stop and report if the tool says the skill is not found.
