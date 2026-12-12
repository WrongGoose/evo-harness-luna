# Dialogue and Menu Handler

Resolve active dialogue and simple menus carefully, checking game context after each input and stopping when the interaction ends or needs a deliberate choice.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Navigate the current dialogue or menu from its visible state, verify each selection change, and avoid repeating inputs that produce no visible menu progress.

## Returns when

The dialogue/script has ended and current game state confirms the next actionable mode, or progress is blocked by a distinct non-dialogue state.

## Instructions

Handle dialogue and menus by reading the current visible selection and context before each input. Unchanged map coordinates are expected while a menu is open and are not evidence that a menu input failed. Verify cursor movement from the visible menu state, not from overworld coordinates. If a directional input does not visibly change the selection, do not repeat it blindly: check for a boundary, wraparound, or a different menu state, then use the appropriate confirm or cancel button only when its effect is understood. Avoid selecting or using consumables when the task only requires inspection. Close nested menus deliberately and verify the resulting screen before continuing. For quest items or objective status, distinguish a partial pocket listing from definitive evidence that an item is absent.
