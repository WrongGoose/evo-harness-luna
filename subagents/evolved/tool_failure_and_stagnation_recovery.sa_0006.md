# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Resolve the latest tool failure or no-progress loop, verify the current game state, and resume only with a valid, evidence-supported action.

## Returns when

Return once a valid action is selected or performed, or when the current blocker requires orchestrator input.

## Instructions

Recover from tool failures and stagnation without repeating failed calls. On a 'skill not found' response, treat that exact ID as unavailable; do not retry it or substitute a descriptive skill name unless a valid executable ID has been confirmed. Reading a skill or memory entry does not guarantee it is runnable. On argument/schema errors, stop and correct the call using the tool's stated constraint; in particular, do not combine mutually exclusive execute_custom_subagent arguments. After any failed action, verify the game state before deciding whether gameplay changed. Detect repeated coordinates and unproductive backtracking; stop, identify the last confirmed progress and next testable waypoint, then resume with a different verified action. Do not issue a no-op movement as a state refresh.
