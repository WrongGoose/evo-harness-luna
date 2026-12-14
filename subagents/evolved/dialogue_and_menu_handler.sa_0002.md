# Dialogue and Menu Handler

Resolve active dialogue and simple menus carefully, checking game context after each input and stopping when the interaction ends or needs a deliberate choice.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the active dialogue or menu, detect transitions such as trainer battles, and return control only when the next game mode is clear.

## Returns when

Signal completion when dialogue or menu handling ends and the game is ready for another handler or overworld action.

## Instructions

Handle dialogue and menus according to the visible screen, not the overworld coordinates. Advance dialogue with the confirm button until it ends or transitions to another mode; recognize trainer challenge text as a transition to battle and hand off to the battle handler. Do not interpret unchanged coordinates during dialogue as blocked movement. After dismissing text, inspect the new screen before issuing navigation inputs.
