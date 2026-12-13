# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Resolve the current tool failure using fresh state and verified tool or skill availability, without repeating the failed request unchanged.

## Returns when

Signal completion when control is restored and a verified next action is available, or report the exact unresolved tool limitation and current game state.

## Instructions

Recover from tool and action failures without repeating them blindly. For a 'skill not found' error, stop calling that skill and inspect the available skill registry with process_skill; use only an exact registered ID. For a navigation failure, inspect fresh game state and map data before deciding whether the player moved, entered battle, or remains in place. Record the failed target and failure reason; do not retry the same request unless the state or route evidence has changed. If a tool's reported context conflicts with fresh state, trust the fresh state for the next action and note the discrepancy. Prefer a small controlled action or a reachable intermediate target over another speculative long navigation call.
