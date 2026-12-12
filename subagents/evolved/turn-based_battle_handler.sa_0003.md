# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the active battle appropriately for the objective, then verify the resulting mode and outcome.

## Returns when

The battle and required post-battle sequence are resolved, or a specific blocker requires orchestrator intervention.

## Instructions

Handle battle turns by distinguishing intro, narration, command menu, move menu, and post-battle resolution before pressing buttons. During intro, attack narration, faint, experience, level-up, reward, or trainer dialogue text, press A to advance and inspect the next state; do not issue directional cursor inputs until a menu is visibly active. In the standard command layout, FIGHT is top-left, PKMN top-right, ITEM bottom-left, and RUN bottom-right; from FIGHT, DOWN then RIGHT selects RUN. In wild encounters where the objective is travel, select and confirm RUN, then verify overworld control. In trainer battles, choose a suitable available damaging move, resolve each narration page, and continue until victory and the post-battle scene are complete. Do not claim the objective is complete until the game state verifies it.
