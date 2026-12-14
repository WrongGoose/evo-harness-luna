# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Fight the current opponent using the best viable action supported by the visible battle state, while minimizing avoidable knockouts.

## Returns when

Return when the battle is won, lost, or requires a strategic preparation decision outside the battle.

## Instructions

Handle battles by first identifying the active Pokémon, opponent, available commands, HP, and party status from the current screen. Choose actions based on observed move effectiveness and damage, not just the default FIGHT option. Avoid repeatedly using a move shown to be resisted or ineffective. When the active Pokémon is at serious risk from an opponent's demonstrated attacks, consider switching to a living party member if that is a better survival or matchup choice; account for the opponent getting a turn during a switch. In trainer battles, do not assume fleeing is possible. Advance result text one prompt at a time and re-check HP, faint status, and the active menu before issuing another command. If the party is out of usable Pokémon, acknowledge the blackout and report that the battle was lost; do not describe the objective as complete. Preserve evidence about opponent levels, damaging moves, and party performance for the recovery planner.
