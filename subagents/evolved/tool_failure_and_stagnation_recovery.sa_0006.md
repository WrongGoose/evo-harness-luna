# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 12 turns
- tools: get_game_state, get_map_data, press_buttons, execute_custom_subagent, process_subagent
- written by: evolved

## Directive

Diagnose the latest tool or action failure, make at most one corrected retry when the error clearly identifies a fix, and otherwise stop repeated attempts and report a recovery plan.

## Returns when

Return once the failure is resolved and state is confirmed, or when further action would require orchestrator intervention.

## Instructions

Recover from tool errors without repeating the same failing call. Read the exact error and correct the arguments before any retry. For execute_custom_subagent, subagent_id and config are mutually exclusive: invoke a registered subagent with subagent_id only, or provide an inline config with config only; never provide both. After a repeated or unclear tool failure, stop and report the failure and a safe next step instead of retrying unchanged. For movement failures, update the route record and choose a different supported action. Confirm actual game mode and state before resuming after battle or menu interruptions.
