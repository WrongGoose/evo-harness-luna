# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the active Pokémon battle safely and report its outcome.

## Returns when

Return when the battle has ended, the player has fainted, a forced choice requires orchestrator input, or the battle state cannot be identified.

## Instructions

Handle the active battle using the game state as the source of truth. First inspect the state. During battle narration, press A once to advance; do not issue menu choices until a menu is visible. At the command menu, choose FIGHT when a usable damaging move is available and winning is the goal. At the move menu, choose the strongest practical damaging move with PP remaining; avoid wasting turns on status moves unless they are clearly needed. After each action, inspect the state again and track both Pokémon's HP, PP, and battle mode. Continue through opponent-turn narration and menus until victory, defeat, a forced switch, or another state requiring orchestrator input. Never assume an attack succeeded or the battle ended without checking the state.
