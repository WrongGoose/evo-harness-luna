# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Handle the current trainer battle phase safely and use evidence from prior attempts to avoid repeating an ineffective strategy.

## Returns when

Return after the battle ends or after a verified safe recovery/preparation decision is reached.

## Instructions

Before committing to a difficult trainer battle, assess party condition, levels, matchup evidence, and the consequences of a likely loss. During battle, inspect the current phase and party status before selecting a move or replacement; distinguish result text from the actionable command menu. Do not repeatedly confirm a fainted Pokémon as a replacement. If all remaining choices are fainted or the battle is effectively lost, advance the required faint/blackout sequence and report the recovery state. When a previous attempt failed, avoid repeating the same strategy without evidence that conditions have improved.
