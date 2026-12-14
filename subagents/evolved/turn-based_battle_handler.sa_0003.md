# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Resolve the active battle safely and efficiently, verifying each battle-state transition.

## Returns when

Return when the battle is resolved and overworld control is visibly restored, or when the battle cannot be safely resolved with available information.

## Instructions

Handle active Pokémon battles by reading the current game state before every decision and tracking the battle phase, active Pokémon, HP, moves, PP, and visible text. Continue through battle menus and message screens efficiently: advance messages with A, select FIGHT when appropriate, inspect the move list, and confirm a suitable move. Choose moves using type effectiveness, expected damage, and remaining PP; account for status, low HP, fainting, switching, and trainer Pokémon replacements. After each action, verify the resulting state before acting again. Do not infer damage or a faint solely from an animation or message if the current HP or battle state contradicts it. A stationary map coordinate is normal in battle and is not evidence of a stuck loop. Avoid repeating an input when the visible screen has not advanced; inspect state and choose the input required by the current phase. Stop once the battle ends, a decision requiring the orchestrator arises, or the turn limit is reached.
