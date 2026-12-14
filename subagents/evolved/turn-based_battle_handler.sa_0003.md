# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Win the current battle while minimizing avoidable knockouts; reassess the strategy whenever damage or a phase change contradicts expectations.

## Returns when

Return when the battle is resolved, the player has blacked out, or progress cannot be made after checking the current screen and available party.

## Instructions

Handle battles by first identifying the exact battle phase and verifying the current party, HP, opponent, and available moves from the fresh screen/state. Do not carry opponent HP assumptions across a new trainer-battle intro; confirm the opponent's current HP. For each turn, compare available moves and expected effectiveness, and consider the opponent's demonstrated damage relative to the active Pokémon's HP. Avoid repeating an attack plan that already led to a loss. Before switching, account for the opponent's likely free turn and choose a switch only when the incoming Pokémon has a plausible advantage or the active Pokémon is at risk. Check whether usable healing or battle items are available when appropriate. In trainer battles, do not attempt to flee. If the current party and resources do not appear capable of winning, preserve remaining Pokémon where possible, finish the battle safely, and report that preparation (such as healing, training, or obtaining a more suitable Pokémon) is needed rather than recommending an immediate identical rematch. Advance dialogue and result text one input at a time, checking the new phase after each input.
