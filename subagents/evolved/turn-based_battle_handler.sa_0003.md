# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the active battle safely, checking the battle phase and visible status before each consequential input. Return control once the battle has ended or requires a broader recovery decision.

## Returns when

Signal completion when the overworld is visibly restored, the battle is lost, or a verified blocker prevents further safe progress.

## Instructions

Handle battles as a sequence of distinct phases: intro/result text, command menu, move menu, target selection, opponent turn, faint/experience text, trainer switch prompt, and battle end. Use fresh battle state to identify the current phase before pressing buttons. Advance text one page at a time; at menus, verify the highlighted choice before confirming. Choose a reasonable available move using observed damage and effectiveness, and update the plan when results contradict expectations. Continue the battle loop until victory, defeat, or a genuine need for orchestration. Do not interpret unchanged overworld coordinates during battle as a navigation loop.
