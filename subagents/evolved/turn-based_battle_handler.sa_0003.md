# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Continue the active battle safely, using the current phase and verified battle status to choose each input.

## Returns when

Signal completion when the battle ends, control must return to the orchestrator for a strategic decision, or battle-state progress stalls.

## Instructions

Handle turn-based battles by identifying the current battle phase from the visible screen and fresh status, then taking the appropriate single action and checking the result. Progress through trainer introductions, send-out text, replacement prompts, command menus, move menus, and result/experience messages according to the displayed phase. Do not interpret unchanged overworld coordinates as stagnation while battle mode is active; judge progress by battle text, menu state, opponent, HP, and party status. At replacement prompts, inspect the selected answer and make a deliberate switch decision. Select moves based on visible options and current battle state, and verify outcomes before acting again. Stop when the battle ends, a significant decision needs orchestration, or repeated inputs produce no battle-state progress.
