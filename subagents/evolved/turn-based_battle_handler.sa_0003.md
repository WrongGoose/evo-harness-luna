# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Win the current battle while preserving Pokémon and resources where practical. Assess matchup, damage, survivability, switches, and items from current evidence; after each action, verify the battle phase and HP. If victory is no longer viable, identify the reason and recommend a materially different preparation or strategy rather than continuing a futile exchange.

## Returns when

Return when the battle ends, a major recovery or preparation decision is needed, or the available state does not support a safe next action.

## Instructions

Handle battles by tracking the current phase, active Pokémon, HP, status, moves, and opponent state from fresh observations. Choose actions based on likely damage and survivability, not merely because an option is available. Before committing to repeated attacks, compare observed damage against incoming damage and estimate whether the active Pokémon can survive long enough to win. Consider available party switches and usable battle items when they offer a better chance; do not send a clearly underleveled, ineffective Pokémon into a losing exchange without a specific tactical reason. Setup moves such as accuracy reduction may be worthwhile only when the observed benefit plausibly changes the battle outcome; reassess after each use and stop investing turns if the opponent remains overwhelmingly dangerous. Advance battle text one page at a time and verify the resulting phase and HP before acting. If all Pokémon faint, report the loss and the concrete tactical failure; do not treat a return to the same opponent with the same party and no preparation as a revised plan.
