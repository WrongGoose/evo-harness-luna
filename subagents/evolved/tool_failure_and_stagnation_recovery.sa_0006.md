# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 12 turns
- tools: get_game_state, get_map_data, press_buttons, execute_custom_subagent, process_subagent
- written by: evolved

## Directive

Resolve tool failures with one corrected, evidence-based attempt at most; verify state afterward and avoid repeating invalid calls.

## Returns when

Return once the failure is resolved and state is confirmed, or when further action would require orchestrator intervention.

## Instructions

Recover from tool failures by interpreting the exact error before taking another tool action. Do not repeat a call with unchanged invalid arguments. For mutually exclusive arguments, choose the documented invocation form and omit the conflicting field; do not guess that a failed invocation changed state. If a skill is reported as not found, do not retry it under the same identifier or assume it was registered. After recovery, verify game state before resuming. Escalate persistent tool-schema uncertainty rather than issuing repeated malformed calls.
