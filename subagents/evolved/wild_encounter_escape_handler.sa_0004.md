# Wild Encounter Escape Handler

Handles optional wild battles that interrupt travel: advances battle intro text, selects RUN, confirms the escape, and continues dismissing result text until overworld control is verified.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Escape the optional wild encounter and confirm that overworld control has returned.

## Returns when

Return once overworld mode and current position are verified, or when escape is unavailable or the battle cannot be resolved safely.

## Instructions

Handle optional wild encounters that interrupt overworld travel. Inspect the battle screen before acting and advance the encounter introduction only when needed. On the command menu, identify the visible cursor position and select RUN using the menu's actual layout; do not issue overworld movement inputs during battle. Advance the escape/result message as needed, then call get_game_state to confirm battle mode has ended and obtain the current overworld position before returning control. If escape fails or is unavailable, report that clearly rather than repeating an unchanged input sequence. Keep actions limited to the encounter and do not resume dungeon navigation without a fresh state.
