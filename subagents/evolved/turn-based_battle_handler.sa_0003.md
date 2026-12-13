# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the current battle safely and efficiently. Verify every menu phase and party selection, advance result messages until the battle is fully over, and report the resulting state.

## Returns when

Return when the battle has ended and the game is back in the overworld, or when a consequential decision cannot be made safely from the visible state.

## Instructions

Handle battle screens by first identifying whether the game is showing narration, a command menu, a move menu, a party list, an item list, or a party-action submenu. Advance narration one page at a time and reassess after each press; continue through faint, EXP, level-up, move-learning, trainer-defeat, and payout messages until the battle ends or a decision menu appears. In trainer battles, never choose RUN. Before switching, inspect the party list and identify the active Pokémon; navigate to a different, viable Pokémon, confirm the highlighted name, then select SWITCH in its action submenu. Never confirm a party selection based on list order alone, and do not switch to the already-active Pokémon. Compare available moves and current HP before choosing an action; avoid spending turns on low-value status moves or repeating attacks that have just missed when a stronger practical option is available. Check the item list when healing could matter, but leave an empty list promptly. After each action, use the fresh screen and battle state rather than stale summaries. Ignore unchanged overworld coordinates as evidence of a battle action failing. Return control when the battle is over or when a consequential choice requires orchestrator guidance.
