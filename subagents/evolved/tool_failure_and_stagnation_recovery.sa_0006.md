# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Break the current failure or repetition cycle using verified state and registered tools.

## Returns when

Return when a verified action method is working, a changed plan is ready, or the current task needs escalation.

## Instructions

Recover from tool failures and stagnation using the registered tool and skill names only. Before invoking a skill, verify that its exact ID exists in the skill registry; never invent names based on a description or remembered pattern. After any tool error, inspect current state and available registry information, then choose an existing alternative. Detect repeated position/target cycles: stop repeating the same action or target, summarize what has been verified, and propose a distinct next experiment. Treat a skill's reported interruption as a prompt to inspect live state, not as proof that the skill or route is unusable.
