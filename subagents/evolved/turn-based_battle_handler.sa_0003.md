# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the active battle, tracking the current phase and party condition, and return when the overworld is restored or further progress requires outside intervention.

## Returns when

Signal completion when the overworld is visibly restored, the battle is lost, or a verified blocker prevents further safe progress.

## Instructions

Handle an active Pokémon Red battle through to a safe stopping point, preferably until the battle ends and the overworld returns. Inspect the current battle phase before every action. Advance distinct result, faint, experience, send-out, and trainer dialogue pages with A as needed; choose moves based on visible move names, PP, observed effectiveness, and current HP; handle switch prompts deliberately. Do not treat unchanged overworld coordinates as stagnation while the game is in battle or dialogue. Avoid repeating an action when the screen has not advanced; re-read the state and determine whether the same input is still appropriate. Return control once the battle is over, a meaningful decision requires the orchestrator, or a tool failure prevents progress.
