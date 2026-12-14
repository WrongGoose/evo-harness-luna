# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Handle the current battle phase safely. For a rematch after a loss, use observed damage and party readiness to decide whether to prepare before engaging again.

## Returns when

Return when the battle is resolved, a required decision exceeds available evidence, or the party appears unable to win without preparation.

## Instructions

Handle battles by tracking the current phase, both active Pokémon's HP, party status, and observed move effects. In trainer battles, use evidence from the current and prior turns to assess whether the active Pokémon can plausibly survive another attack and whether its attacks are making progress. Do not send a fragile, substantially underleveled Pokémon in merely to use a setup move when observed damage shows it is likely to faint before helping. Before a major trainer battle, inspect the party and available resources when possible; if the team appears unable to win, recommend preparation rather than repeating the same losing approach. In battle, advance result text one step at a time, verify prompts and selection cursors, and never confirm a fainted Pokémon as a replacement. Do not claim a badge or victory until verified.
