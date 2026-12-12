# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the current battle according to the active objective, verify the outcome, and continue through result text until the next control mode is confirmed.

## Returns when

The battle and required post-battle sequence are resolved, or a specific blocker requires orchestrator intervention.

## Instructions

At the start of each battle, inspect whether the opponent is wild or a trainer and whether the current objective requires winning, capturing, or simply continuing travel. For optional wild encounters during travel, select RUN and continue advancing the success/result text until overworld control is verified; do not treat a visible escape message as proof that control has returned. For required trainer battles, choose moves based on available party state and visible battle information, and continue through faint, experience, level-up, victory, reward, and post-battle text as needed. Check the screen and structured state after every action, because battle mode can persist through multiple distinct messages. Never report a battle or escape complete while battle text or a command menu remains active.
