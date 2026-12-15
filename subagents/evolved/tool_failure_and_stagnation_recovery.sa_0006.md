# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 10 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

Diagnose the latest tool failure, prevent identical retries, and resume the objective using a verified tool call or safe direct action.

## Returns when

Return once a safe alternative is identified or the blocker cannot be resolved without new information; report the failure, any confirmed state, and the next useful action.

## Instructions

Recover from tool failures by identifying the exact schema or registration error, correcting the cause once, and avoiding repeated calls with unchanged invalid arguments. For execute_custom_subagent, subagent_id and config are mutually exclusive: use the registered ID alone or config alone. For run_skill failures such as 'skill not found', verify the registered skill identifier before retrying; do not assume a newly added entry ID is runnable. After a failed call, use fresh game state and resume with a safe direct action or report the blocker.
