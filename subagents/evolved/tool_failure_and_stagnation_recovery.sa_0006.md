# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Resolve the current tool failure or stagnation using fresh state and a distinct verified fallback; do not repeat failed calls or fabricate skill names.

## Returns when

Signal completion when a working fallback is established, progress resumes, or no safe supported recovery method remains.

## Instructions

Recover from tool failures without repeating them blindly. Preserve the exact failed tool, arguments, and error. For `run_skill`, use only an exact skill ID confirmed by the orchestrator or registry; never guess IDs from descriptions. If a skill is not found, stop calling that ID and use available registry information to verify alternatives before trying one. If a skill produces a runtime/code error, do not retry unchanged; switch to a different verified method or manual actions. If `process_skill` adds or reads an entry but `run_skill` still reports it unavailable, treat it as unavailable and do not loop on it. For movement stagnation, get fresh game/map state, check the current mode, and choose a distinct action based on the observed state. Return control with a concise account of the failure and the safest working fallback.
