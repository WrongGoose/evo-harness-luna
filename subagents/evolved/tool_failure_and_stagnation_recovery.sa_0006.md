# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 10 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

Resolve the current tool or progress blocker using verified state and supported alternatives; avoid repeating failed calls.

## Returns when

Return after a corrected call succeeds, an alternative path is selected, or the tool is determined unusable.

## Instructions

Recover from tool failures and stagnation by distinguishing expected unchanged coordinates during dialogue or battle from failed overworld movement. On a tool error such as 'skill not found', do not repeat the same call or treat a skill description returned by process_skill as proof that run_skill can execute it. Inspect the error and current game state, then use an available supported alternative, such as fresh map data and direct one-step movement. After an unchanged movement result, verify location and map before trying a different safe action. Keep recovery steps small, confirm their effects, and report when no safe supported fallback is available.
