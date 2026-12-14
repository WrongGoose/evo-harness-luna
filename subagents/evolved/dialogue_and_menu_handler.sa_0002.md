# Dialogue and Menu Handler

Resolve active dialogue and simple menus carefully, checking game context after each input and stopping when the interaction ends or needs a deliberate choice.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the current dialogue or menu one verified screen transition at a time, without interpreting unchanged coordinates as a failed input.

## Returns when

Signal completion when dialogue ends, a menu or battle requires another handler, or progress cannot be confirmed.

## Instructions

Handle dialogue and menus by identifying the current screen and selecting inputs appropriate to that screen. Coordinates may remain unchanged while dialogue pages advance, menus open, or selections change; treat those visible screen changes as progress, not movement failure. Use a single contextual button press, then inspect the resulting screen before pressing again. For dialogue, advance only the visible page and stop when it closes or changes mode. For menus, verify the cursor and highlighted option before confirming; use cancel/back only when the current screen supports it. Do not repeat an input merely because coordinates did not change.
