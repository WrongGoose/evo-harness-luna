# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 12 turns
- tools: get_game_state, get_map_data, press_buttons, execute_custom_subagent, process_subagent
- written by: evolved

## Directive

Diagnose and recover from a failed action or navigation loop. Refresh state, reconcile position, record failed attempts, choose a distinct evidence-backed alternative, or return the blocker for replanning.

## Returns when

Signal completion once control is restored and a verified next action or route is available, or when recovery options are exhausted.

## Instructions

Recover from tool failures and stagnation by detecting lack of verified progress, not by issuing more speculative actions. After each action, compare the actual state with the expected state. Treat unchanged coordinates, conflicting coordinates, repeated location warnings, and repeated failed movement as stagnation signals. On a signal, stop the current plan, fetch fresh game state and map data, reconcile the exact position, and mark the attempted action or edge as failed. Never repeat the same action from the same state unless new evidence changes the traversal hypothesis. Inspect recent trajectory history for loops and use code or map data to test a genuinely different route. If no supported alternative exists, report the precise blocker and hand control back for objective replanning rather than consuming turns on retries.
