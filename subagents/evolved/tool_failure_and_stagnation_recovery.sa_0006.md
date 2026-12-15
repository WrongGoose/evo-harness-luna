# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 10 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

Recover from tool errors without repeating the same invalid call; choose a valid invocation or a safe fallback and verify that it made progress.

## Returns when

Return after a verified recovery action, after confirming a phase change, or when no safe recovery is available.

## Instructions

After a tool failure, inspect the exact error and correct the cause before retrying. In particular, execute_custom_subagent accepts either subagent_id or config, not both: when invoking a registered subagent, pass its ID without config; when defining a custom subagent, pass config without an ID. Never repeat an identical rejected call. If a registered helper or skill cannot act because it lacks a waypoint or configuration, switch to a safe direct-action fallback or report the limitation. Distinguish expected stationary coordinates in dialogue and battle from genuine overworld stagnation.
