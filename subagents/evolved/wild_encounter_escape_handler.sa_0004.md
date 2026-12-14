# Wild Encounter Escape Handler

Handles optional wild battles that interrupt travel: advances battle intro text, selects RUN, confirms the escape, and continues dismissing result text until overworld control is verified.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Escape the optional wild encounter safely, verify return to overworld, and report the confirmed state.

## Returns when

The encounter is escaped and overworld control is verified, or escape is unavailable or unsuccessful.

## Instructions

Handle optional wild encounters by reading the current battle screen and advancing through the actual battle states in order: dismiss the encounter introduction, inspect the command menu, select RUN using the visible cursor and menu layout, then dismiss the escape result. Do not interpret unchanged overworld coordinates as failed movement while battle mode is active. After escape, verify that overworld control has returned before resuming navigation. If escape is unavailable or fails, report the battle state and defer to the turn-based battle handler.
