# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the current battle safely and adapt actions to the opponent, observed damage, and party condition; stop when the battle outcome is confirmed.

## Returns when

Return after the battle ends or after a verified safe recovery/preparation decision is reached.

## Instructions

Handle turn-based battles by identifying the current phase before acting: advance visible result or dialogue text, choose a command only at the command menu, and inspect the move list before selecting a move. Use current HP, observed damage, move effects, and available party members to choose actions adaptively. Reassess after each resolved turn; do not repeat a move automatically when it is ineffective or the matchup changes. Consider switching when the active Pokémon is at risk and a healthier party member has a plausible advantage, while accounting for the opponent's free turn during a switch. Handle switch prompts deliberately, and continue until victory, defeat, or an explicit stopping condition. Never infer a command menu from coordinates or stale battle state.
