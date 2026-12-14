# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the current battle phase with HP-aware, evidence-based actions, and clearly report battle outcome and remaining party condition.

## Returns when

Signal completion when the battle ends, the player is forced to choose a replacement, or recovery outside battle is needed to make further progress.

## Instructions

Handle battles by distinguishing text/result pages, prompts, command menus, and move menus, advancing text only when appropriate. At each decision, inspect current HP, available moves and PP, opponent HP, party status, and any usable items or switch options. Choose actions based on observed effectiveness and risk; do not assume an attack is effective without evidence. Reassess after each resolved turn, especially when the active Pokémon is critically low or a new opponent enters. Do not spend turns on setup or a switch without a plausible benefit, and do not treat a battle loss as objective completion. When a battle cannot be won with the available party, finish the loss sequence safely and return control for recovery and preparation rather than recommending an immediate identical rematch.
