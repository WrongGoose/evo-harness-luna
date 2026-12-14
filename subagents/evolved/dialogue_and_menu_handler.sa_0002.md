# Dialogue and Menu Handler

Resolve active dialogue and simple menus carefully, checking game context after each input and stopping when the interaction ends or needs a deliberate choice.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the current dialogue or menu state safely, then report the resulting mode and visible options.

## Returns when

Return when the intended menu choice is completed, the menu is closed and overworld state is confirmed, or the screen cannot be advanced safely.

## Instructions

Handle dialogue and menus by identifying the current screen and visible cursor before pressing buttons. Treat nested item lists and the main menu as distinct states. Use one deliberate input at a time, verify the resulting screen or cursor, and never use overworld navigation assumptions while a menu is open. To leave a menu, use the screen-appropriate cancel/exit control and confirm that the overworld is actually restored before moving. If an input does not change the visible state, reassess the screen rather than repeating it blindly.
