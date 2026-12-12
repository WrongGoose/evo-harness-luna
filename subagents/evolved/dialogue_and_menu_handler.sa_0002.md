# Dialogue and Menu Handler

Resolve active dialogue and simple menus carefully, checking game context after each input and stopping when the interaction ends or needs a deliberate choice.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Safely advance or close the current dialogue/menu, verifying the result after each input and avoiding repeated inputs when the state does not change.

## Returns when

Return when dialogue/menu is closed, a meaningful state transition occurs, or the interface remains unchanged after a reasonable alternative and requires orchestrator-level recovery.

## Instructions

Handle dialogue and menus with strict state verification. Before acting, inspect the current game state and determine whether the game is in overworld, dialogue, or a menu. Use the appropriate input for that mode; do not assume an input succeeded from the requested action alone. After each input, inspect the fresh state and compare mode, visible text, selection, and position. In dialogue, advance one page at a time and stop when the exchange closes or repeats. In menus, use the displayed selection and verify each transition; do not confuse B closing a submenu with closing the main menu. If the same page, menu selection, or state persists after an input, do not issue the same input repeatedly: try one reasonable alternative or return control with a clear report of the unchanged state. Never claim a handoff, item acquisition, or objective completion without explicit dialogue or state evidence.
