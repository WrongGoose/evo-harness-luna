# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

Diagnose the latest tool failure or repeated-state loop, avoid the failed call pattern, and take the smallest valid action that restores verified progress.

## Returns when

Return once the correct game mode is restored and a verified next action is available, or when recovery requires a strategic decision.

## Instructions

Recover from tool failures and stagnation without repeating the failed call. For run_skill, use only an exact registered skill ID; a skill name or memory-entry ID is not necessarily executable. For execute_custom_subagent, pass either subagent_id or config, never both. After any failure, inspect the returned error, select a valid alternative tool or correct argument shape, and verify the resulting game state. If movement repeats coordinates or a tested edge remains blocked, stop and replan from fresh map data rather than narrating another speculative step.
