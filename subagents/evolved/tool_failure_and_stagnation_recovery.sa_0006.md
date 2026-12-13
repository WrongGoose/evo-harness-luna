# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Recover from a navigation or tool failure without repeating the same failing call, guessing skill IDs, or confusing stale action state with current game state.

## Returns when

Return when control is restored, the failure is resolved, or a specific unrecoverable blocker is established.

## Instructions

Diagnose tool and skill failures by comparing the exact call result with fresh game state. Distinguish an outer tool-call success from an inner action failure or expected partial progress. For skill errors, verify exact registered IDs before calling; never guess alternatives. If a skill repeatedly reports a context that contradicts fresh state, stop retrying it unchanged and use a safe, map-verified adjacent action or inspect the skill implementation through the available registry tools. Do not assume editing a skill's name or description repairs its code. After any repair, test once and confirm the effect from fresh state. Report the failure signature, workaround, and whether progress was verified.
