# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 10 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

Recover from the latest tool failure or stagnation without repeating the same failing action.

## Returns when

Return once the failure is resolved, a safe direct-tool fallback is underway, or further recovery is not productive.

## Instructions

Diagnose tool failures from the exact error before retrying. For execute_custom_subagent, treat subagent_id and config as mutually exclusive: when invoking a registered subagent, pass subagent_id only; when creating an ad hoc subagent, pass config only. Never repeat an identical failed call. After a failure, either construct a corrected call or continue with available direct tools if the subagent is unnecessary. Keep recovery bounded: make at most one corrected retry, then report the failure and proceed safely. For movement stagnation, compare confirmed location and fresh map/preview evidence before choosing another action; do not shuttle between tiles without a new route hypothesis.
