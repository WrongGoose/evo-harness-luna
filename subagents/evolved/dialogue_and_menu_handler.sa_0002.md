# Dialogue and Menu Handler

Resolve active dialogue and simple menus carefully, checking game context after each input and stopping when the interaction ends or needs a deliberate choice.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the active dialogue or menu efficiently, stopping at the next meaningful choice, battle phase, or completed interaction.

## Returns when

Signal completion when dialogue ends, a menu or battle requires another handler, or progress cannot be confirmed.

## Instructions

Handle dialogue and menu states by inspecting the current screen and advancing only when appropriate. In a continuous dialogue, advance through distinct pages efficiently while checking for a changed state; stop when dialogue ends, a battle begins, or a choice/menu requires a decision. Do not mistake unchanged coordinates during dialogue for a movement failure. In battle result text, advance through successive result pages until the command menu or a meaningful decision appears, while checking game state and avoiding extra inputs after a transition.
