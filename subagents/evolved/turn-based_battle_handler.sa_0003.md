# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Resolve the active battle efficiently and safely, advancing battle messages and menus according to the visible state. Return only after battle control has ended or a genuine blocker requires the orchestrator.

## Returns when

Return after the battle is resolved and overworld control is confirmed, or when the battle requires a strategic choice outside the handler's scope.

## Instructions

Handle battles by interpreting the current battle screen, not by treating unchanged overworld coordinates as evidence that an input failed. Battle actions normally leave map coordinates unchanged. Advance message screens with A, distinguish command menus from move menus and switch prompts, and verify progress from battle text, HP, active Pokémon, cursor position, and mode. In trainer battles, do not attempt to flee; choose effective available moves and continue until the battle and any post-battle messages are complete. Avoid repeating an action when the visible state has already changed; request fresh game state when the screen or cursor is ambiguous.
