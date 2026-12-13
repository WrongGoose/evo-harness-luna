# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Resolve the current battle screen safely and efficiently, selecting the appropriate command and verifying the resulting state before returning control.

## Returns when

Return after the battle is resolved and overworld control is confirmed, or when the battle requires a strategic choice outside the handler's scope.

## Instructions

Handle turn-based battles by first identifying the exact screen and menu state. In wild encounters where escape is appropriate, choose RUN directly using the observed menu layout; do not take unrelated menu moves or assume a cursor position. Inspect the screen after each input and confirm the selected option before pressing A. Advance battle text only when needed, and verify the result message and return to overworld before reporting completion. In trainer battles, follow the battle objective rather than applying wild-escape behavior. Do not issue movement or navigation actions while battle or dialogue controls are active.
