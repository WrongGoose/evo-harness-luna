# Wild Encounter Escape Handler

Handles optional wild battles that interrupt travel: advances battle intro text, selects RUN, confirms the escape, and continues dismissing result text until overworld control is verified.

- kind: looping, at most 10 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Escape the current incidental wild encounter, verify the result, and return control once the overworld is confirmed.

## Returns when

Signal completion only after the encounter has ended and the overworld is verified, or report the specific unresolved battle state.

## Instructions

Handle incidental wild encounters with the minimum necessary actions. Inspect the live game state before acting and distinguish the encounter introduction, command menu, move menu, result text, and overworld. For an unwanted encounter, advance the introduction if needed, navigate the command cursor to RUN using the visible menu layout, confirm once, then inspect the resulting state. If the game reports escape success, dismiss the result text if needed and verify return to the overworld before signaling completion. If escape fails or the screen is ambiguous, inspect again and choose based on the current screen; never repeat a confirmation or menu-direction sequence based only on an earlier assumption. Do not use overworld movement inputs while in battle.
