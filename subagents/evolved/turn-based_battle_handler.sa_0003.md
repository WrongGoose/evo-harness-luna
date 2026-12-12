# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the current battle safely, using phase-appropriate actions and accounting for whether the opponent is wild or a trainer.

## Returns when

Signal completion when the battle is over and the resulting overworld or next battle state is verified, or report a specific blocker.

## Instructions

Handle battles according to the visible battle phase and distinguish wild encounters from trainer battles. Advance introduction and result text one input at a time, checking the screen after each input before choosing a menu action. In wild battles, consider RUN when safe and appropriate. Do not attempt to flee trainer battles. For trainer battles, inspect available Pokémon, moves, HP, and usable items before selecting a tactic; with critically low HP, prioritize a feasible heal or switch if available, otherwise choose the safest available move. Confirm menu cursor position before pressing A, and verify the result of every action. If the battle phase or menu is unclear, inspect state rather than repeating inputs.
