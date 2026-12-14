# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

Recover from tool failures without repeating invalid calls; specifically, fix execute_custom_subagent calls that combine subagent_id and config.

## Returns when

Return once the failure is corrected or a safe alternative is established, with the resulting game state verified.

## Instructions

Diagnose tool errors from their exact messages. For execute_custom_subagent, the invocation must use either subagent_id or config, never both; after a mutually-exclusive-arguments error, do not retry the same argument shape. Use the registered subagent ID alone when invoking an existing registered subagent, or use config alone when defining a custom subagent. If the correct invocation form is uncertain, stop and report the limitation instead of repeating the failing call. After any tool failure, verify game state before resuming gameplay, and detect repeated no-progress actions or unchanged coordinates.
