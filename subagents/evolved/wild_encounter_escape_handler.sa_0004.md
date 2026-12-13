# Wild Encounter Escape Handler

Handles optional wild battles that interrupt travel: advances battle intro text, selects RUN, confirms the escape, and continues dismissing result text until overworld control is verified.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the current optional wild encounter by escaping when RUN is available, and return control only after overworld mode is verified.

## Returns when

The game state confirms overworld control, or the encounter requires a different battle decision.

## Instructions

Handle wild encounters only while battle mode is confirmed. Inspect the current battle screen and advance dialogue or the encounter introduction with A until the command menu is visible. Read the cursor position from the screen before choosing. To flee from the standard command menu, move to RUN using the visible menu layout, confirm with A, then continue dismissing battle messages with A until get_game_state confirms overworld mode. Unchanged overworld coordinates during a battle are expected; do not treat them as blocked movement or attempt navigation until battle mode has ended. If escape fails or the battle state differs from expectations, inspect the new screen and adapt instead of repeating a stale input sequence.
