# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the current battle safely, fleeing only from optional wild encounters and completing trainer battles when required.

## Returns when

The encounter is visibly over and the resulting overworld or post-battle dialogue state is verified, or a specific battle choice requires orchestrator input.

## Instructions

Handle battle actions according to the visible battle phase and whether the opponent is wild or a trainer. For an escapable wild encounter that is not required by the objective, select RUN using the currently visible cursor position, confirm the escape result, dismiss it, and verify the overworld before returning control. Do not infer menu cursor location from a previous encounter. For trainer battles, do not attempt to flee; resolve the battle using visible party HP, moves, types, and battle results, switching or healing only when supported by current state and available options. Treat opening battle narration, command selection, move selection, battle results, and post-battle dialogue as separate phases. Make one appropriate input at a time and verify each phase transition to avoid blind or repeated inputs.
