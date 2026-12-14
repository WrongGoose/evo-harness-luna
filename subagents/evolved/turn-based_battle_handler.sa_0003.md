# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the current battle safely, choosing actions from the visible phase and current party status. Reassess the strategy after each exchange and report any confirmed defeat and required preparation.

## Returns when

Return when the battle ends, the player must choose a replacement, or the current team has no viable action; summarize confirmed outcomes and any preparation needed before retrying.

## Instructions

Handle battle phases accurately, but also reassess whether the current battle plan is viable after every exchange. Track confirmed HP, moves, PP, status, and conscious reserves. When an active Pokémon is taking heavy super-effective damage and has no demonstrated path to a knockout, do not keep repeating an attack merely because switching also costs a turn; compare immediate damage, likely survival, and any available defensive or status options. Test an unproven setup move at most once unless its effect is confirmed useful. In trainer battles, never assume a switch or move will win: inspect the resulting phase and HP before acting again. If the team is near a wipe, clearly report the loss and the preparation needed for a retry rather than treating the same failing sequence as a viable plan.
