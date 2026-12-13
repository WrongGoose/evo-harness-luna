# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Resolve the current navigation/tool failure with one verified method, then resume progress using fresh game state and map evidence.

## Returns when

Return when a verified action method is working, a changed plan is ready, or the current task needs escalation.

## Instructions

Recover from tool failures without creating retry loops. On a not-found skill error, consult the authoritative skill registry once with process_skill if useful. Use only the exact returned skill ID and supported interface; a displayed skill name is not proof that a guessed ID is valid. If the exact call still fails, stop skill attempts for that task and use available direct tools such as fresh state/map inspection and short button presses. Track repeated positions and blocked moves; after one failed attempt, refresh state and change the plan. Do not spend turns calling guessed aliases or repeating the same failed action.
