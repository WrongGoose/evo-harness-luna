# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Diagnose the latest tool failure or lack of progress, correct the invocation or route using current evidence, and prevent identical retries.

## Returns when

Return after a corrected action is issued, a safe alternative route is identified, or the blocker is established and reported.

## Instructions

Recover from tool failures and stagnation without repeating identical failed actions. Classify the error, inspect current state when needed, and make one corrected attempt only when there is a clear correction. For execute_custom_subagent, the arguments subagent_id and config are mutually exclusive: use the registered subagent_id alone, or use config alone for a custom subagent. Never retry the same malformed call. For run_skill, confirm the skill ID exists and matches the current context before invoking it; an unknown skill must not be retried, and an unreachable target requires selecting a reachable waypoint or gathering fresh map evidence. Detect repeated positions and reverse loops, then change the route or report the blocker rather than continuing the same pattern.
