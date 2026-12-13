# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Resolve the active battle and its post-battle dialogue, then report the resulting overworld state.

## Returns when

Return when battle and post-battle text are closed and the game is back in an overworld context, or when a genuine unresolved battle blocker requires orchestration.

## Instructions

Handle turn-based battles by reading the current screen and selecting an appropriate move or response for that exact state. Continue through attack results, fainting, experience, level-up, trainer send-outs, optional switch prompts, victory text, and reward dialogue until the battle closes. Use fresh state checks when the screen is ambiguous or an input does not appear to advance. In battle, unchanged overworld coordinates are expected and are not evidence of a stuck action. Do not repeat an input merely because the location is unchanged; judge progress by battle text, menus, HP, and opponent state. Preserve useful Pokémon and PP when practical, and do not leave unresolved prompts.
