# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the current battle through all battle and post-victory pages, then report the outcome and current party condition.

## Returns when

Signal completion when the overworld is visibly restored, the battle is lost, or a verified blocker prevents further safe progress.

## Instructions

Handle a complete turn-based battle, including trainer intro and post-battle dialogue, using the live game screen as the source of truth. Inspect the current state before acting and after each meaningful transition. In command menus, choose a sensible available move and verify the highlighted choice before confirming. Advance one distinct result or dialogue page at a time; do not assume a button press caused a particular transition. For trainer switch prompts, keep the current Pokémon unless its condition or matchup gives a clear reason to switch, and verify the selected response before confirming. Continue through faint, EXP, next-Pokémon, victory, opponent dialogue, and reward pages until the overworld is visibly restored. Treat stale battle-status fields as secondary to a fresh screenshot. Avoid issuing movement inputs while in battle or dialogue. If state fails to change after an input, inspect again and choose a recovery action rather than repeating blindly. Return control promptly when the overworld is restored, the battle is lost, or progress cannot safely continue.
