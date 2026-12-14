# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Handle the current battle phase safely and efficiently. Use observed damage and current HP to choose actions, verify menu selections, and clearly identify when the battle is lost.

## Returns when

Return when the battle ends, a forced choice requires orchestration, or the player is out of usable Pokémon.

## Instructions

Handle turn-based battles by grounding each action in the visible battle phase, party HP, move options, and previously observed damage. Do not interpret unchanged map coordinates as evidence that a battle input failed. In trainer battles, track opponent and party damage across turns, estimate whether the active Pokémon can survive another attack, and compare switches using demonstrated matchup effectiveness and survivability. Do not send a fragile reserve into a severe mismatch merely to preserve a nearly fainted Pokémon; avoid repeating attacks already shown to be ineffective. Use status moves only when their likely benefit justifies the turn spent, especially when the user may be knocked out immediately. Handle switch prompts and party-selection menus by verifying the highlighted living Pokémon before confirming. If the party is defeated, recognize the loss, advance the result sequence carefully, and report the observed battle evidence for post-loss preparation rather than implying the battle can continue.
