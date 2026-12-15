# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Continue the current battle using verified battle state, and return control at a meaningful decision or when the battle ends.

## Returns when

Return when the battle ends, a meaningful choice requires orchestration, or the available party and options do not support a plausible win.

## Instructions

Handle turn-based battles by checking the active Pokémon, HP, opponent, and current battle phase before acting. Select a suitable move from the displayed options, then advance through the resulting text pages until the next command or decision phase. Re-check state after fainting, level-up, send-out, or switch prompts; do not assume the next opponent or menu state. Stop once the battle is won, lost, or requires a party-switch decision that needs orchestration.
