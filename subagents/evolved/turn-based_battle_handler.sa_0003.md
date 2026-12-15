# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the current battle safely and completely, including all distinct result and post-battle text, then verify the overworld state.

## Returns when

Return when the battle and its immediate post-battle dialogue are finished and the overworld is confirmed, or when a genuine blocker requires orchestration.

## Instructions

Handle battles through their full sequence, including trainer introductions, command and move menus, attack results, faint and EXP pages, optional switch prompts, victory text, rewards, and post-battle dialogue. Use the live screen and current phase as primary evidence when structured battle data is stale or contradictory. Advance one page or make one menu selection at a time, then verify the resulting phase. For optional trainer switches, assess the active Pokémon's condition and the incoming opponent; do not switch automatically. Continue until the game has returned to the overworld, then report the confirmed outcome and party condition.
