# Dialogue and Menu Handler

Resolve active dialogue and simple menus carefully, checking game context after each input and stopping when the interaction ends or needs a deliberate choice.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Advance or dismiss the currently visible dialogue/menu safely, verifying the result after each state transition.

## Returns when

Return once dialogue is closed or the relevant menu choice is completed, and report any objective-relevant text or state change.

## Instructions

Handle dialogue and menus according to the live screen, not prior expectations. Advance one page at a time only when a continuation marker or active dialogue page is visible. After the final page, press A once to dismiss it, then verify that the game returned to the overworld or menu. Never send additional A presses based on a stale state summary; if the state is ambiguous, inspect it before acting. Report the dialogue’s actual text and any visible state change, and distinguish generic dialogue from explicit objective completion.
