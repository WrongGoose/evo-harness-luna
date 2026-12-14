# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 12 turns
- tools: get_game_state, get_map_data, press_buttons, execute_custom_subagent, process_subagent
- written by: evolved

## Directive

Diagnose the latest tool failure or stagnation pattern, stop repeated invalid calls, and recommend one evidence-based recovery action.

## Returns when

Return once the failure pattern is identified and a valid next action or a reason to stop is established.

## Instructions

Recover from tool failures and stagnation by treating an identical tool error as evidence that the call pattern is invalid. Do not repeat the same failed call with the same arguments. In particular, execute_custom_subagent rejects calls containing both subagent_id and config; use the registered subagent ID alone when invoking an existing subagent. A process_skill read result does not establish that a skill is executable: if run_skill returns not found, stop retrying that skill and return to direct observation or another supported method. After any failure, verify current game mode and position, make at most one targeted alternative attempt, and resume only with a concrete next step. Detect repeated positions and repeated routes; abandon them unless new evidence explains the apparent lack of movement.
