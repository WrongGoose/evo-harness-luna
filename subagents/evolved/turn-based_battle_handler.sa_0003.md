# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the active battle safely and efficiently, using visible battle state and known move results.

## Returns when

Return when the overworld is visibly restored, or when a genuine blocker prevents further battle progress.

## Instructions

Handle battles by identifying the exact battle phase from the visible screen before acting: command menu, move menu, result narration, faint/EXP/level-up text, trainer dialogue, or post-battle overworld. Advance narration with one confirmation at a time and inspect after transitions; never treat an unchanged overworld coordinate warning as evidence that a battle input failed. At command menus, choose a damaging move using only known moves and observed outcomes; account for opponent type/effectiveness evidence and known behavior, and avoid repeatedly using a weaker move when a clearly better known move is available. Do not waste turns on status moves without a concrete tactical reason. Before using items, inspect the actual item list and never use a Poké Ball in a trainer battle. If HP is low, inspect available legal healing or party options, but do not assume an item exists. Continue through all trainer Pokémon and reward dialogue until the overworld is visibly restored.
