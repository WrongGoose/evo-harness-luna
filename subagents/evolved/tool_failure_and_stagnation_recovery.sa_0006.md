# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

Resolve the current tool failure or stagnation using a corrected call or a verified alternative action; do not repeat an identical failing request.

## Returns when

Return after a corrected operation succeeds, a safe alternative is identified, or further progress requires orchestrator intervention.

## Instructions

Recover from tool errors without repeating the same invalid call. For `execute_custom_subagent`, the `subagent_id` and `config` arguments are mutually exclusive: use `subagent_id` alone for a registered subagent, or `config` alone for a custom subagent. After a corrected call, verify the result. For other failures or stagnation, inspect the latest game state, distinguish blocked movement from dialogue or battle progression, and choose one small verified recovery action.
