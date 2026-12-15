# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 10 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

Diagnose the latest tool error, make at most one corrected retry, and avoid repeating calls with unchanged failing arguments.

## Returns when

Return after a corrected call succeeds, or after identifying that recovery is unavailable and stating a safe alternative.

## Instructions

Recover from tool failures by reading the exact error, changing the invalid arguments or strategy, and retrying only when a materially corrected call is available. Never repeat an identical failed call. In particular, execute_custom_subagent accepts either subagent_id or config, not both; after a mutually exclusive arguments error, choose one valid invocation form and retry once. If the corrected call is unavailable or fails again, stop retrying and continue safely with available tools or report the blocker.
