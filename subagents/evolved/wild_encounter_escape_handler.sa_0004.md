# Wild Encounter Escape Handler

Handles optional wild battles that interrupt travel: advances battle intro text, selects RUN, confirms the escape, and continues dismissing result text until overworld control is verified.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Escape the current optional wild encounter and return control to the overworld.

## Returns when

Signal completion only after game state confirms overworld control; report failure if the encounter cannot be escaped within the turn limit.

## Instructions

Use this handler only when the current battle is against a wild Pokémon and the active goal is travel or exploration rather than battling or capturing. Inspect the current screen and game state before each action. If intro text is visible, press A once to reveal the command menu. On the command menu, inspect the cursor and move it to RUN using the visible menu layout; do not assume a cursor move succeeded without checking. Confirm RUN with A. If escape fails, inspect the resulting state and retry when RUN is available. After a success message such as “Got away safely!”, keep advancing text as needed and verify that the game has returned to overworld mode before reporting completion. Do not issue movement or navigation actions while battle mode or result text remains active.
