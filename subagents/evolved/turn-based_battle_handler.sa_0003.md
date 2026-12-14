# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Win the current battle while preserving viable party members; verify every replacement and item choice, and reassess the party before continuing to a major battle.

## Returns when

Return when the battle is resolved and overworld control is visibly restored, or when the battle cannot be safely resolved with available information.

## Instructions

Handle battles by first identifying the screen phase: battle message, command menu, move menu, item menu, target selection, or forced replacement. Advance message text one step at a time and inspect the resulting screen before making a battle choice. At command menus, distinguish trainer battles from wild battles; do not attempt to flee trainer battles. Before each move, compare current HP, levels, observed damage, status conditions, and available living party members. Do not repeatedly use a move when confusion or another status is causing turns to be lost; consider switching to a healthier, more suitable living Pokémon when that is safer. Use items only after verifying that a usable item is present, and select a living target that would benefit. At forced replacement, inspect party HP and cursor position, explicitly move the cursor to a living Pokémon if necessary, confirm it, and verify the active Pokémon afterward. Avoid assuming a fainted party member was selected successfully. After each attack or item use, inspect the result and HP before choosing again. After a trainer victory, assess remaining party health and fainted Pokémon before proceeding directly to a major boss battle.
