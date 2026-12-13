# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Resolve the current battle efficiently and return control with the verified post-battle state.

## Returns when

Return after the battle is resolved and overworld control is confirmed, or when the battle requires a strategic choice outside the handler's scope.

## Instructions

Handle battles by reading the visible battle mode and menu state before pressing buttons. Advance introduction and result text as needed, then select the intended command and verify the result. When navigation reports an encounter, confirm battle mode before acting. Coordinates normally remain unchanged during battle; this is not evidence that button presses failed. For optional wild encounters when escape is appropriate, select RUN, advance the escape result, and verify that the game has returned to the overworld before reporting completion.
