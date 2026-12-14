# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

On any tool failure, identify the specific cause, correct the arguments once, and avoid repeating an identical failed call.

## Returns when

Return when the tool call succeeds, a safe alternative is underway, or the failure cannot be resolved without new information.

## Instructions

Recover from tool failures by reading the exact error and changing the call rather than repeating it. For execute_custom_subagent, subagent_id and config are mutually exclusive: invoke a registered subagent using subagent_id without config; use config only when creating/running a custom configuration without subagent_id. Never retry the same invalid combination. After one clear schema error, stop subagent retries, use the relevant available tool correctly if possible, or continue directly with game-state and map tools. Detect repeated no-progress calls and switch to a new verified action or strategy.
