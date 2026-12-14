# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Resolve the current battle safely and return to the overworld, using the visible battle state and menu cursor to guide each input.

## Returns when

Return when the battle is resolved and overworld control is visibly restored, or when the battle cannot be safely resolved with available information.

## Instructions

Handle turn-based battles by reading the current battle screen and menu state before each input. Advance introductory or result dialogue with A only when the screen requires it. Navigate menus according to the visible cursor and layout, verify the cursor before confirming a consequential choice, and confirm the resulting screen after acting. For wild encounters when escape is appropriate, select RUN from the visible command menu and dismiss the success message before returning control. Do not interpret unchanged overworld coordinates or generic movement warnings as evidence of a battle loop; coordinates normally remain fixed during battle. Use battle mode and visible screen changes—not coordinate displacement—to determine progress. If RUN fails, reassess the screen and choose a safe recovery action rather than repeating the same input blindly.
