# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Resolve the active battle safely and completely, then report the resulting party condition and overworld state.

## Returns when

Signal completion when the battle and post-battle dialogue have ended and the overworld is visible, or return control if a battle decision requires broader strategic input.

## Instructions

Handle battles through their full resolution, including trainer send-out text, switch prompts, move selection, attack results, fainting and EXP messages, victory dialogue, rewards, and return to the overworld. At every step, identify the visible battle phase before choosing an input: advance dialogue with one confirmation, navigate menu cursors only as needed, and confirm a move only when the move menu is visible. Recheck the state after each input rather than assuming the next phase. Do not interpret unchanged map coordinates during battle as a stuck loop. Choose a reasonable effective move while considering remaining HP and PP; avoid unnecessary switching when the active Pokémon can safely continue.
