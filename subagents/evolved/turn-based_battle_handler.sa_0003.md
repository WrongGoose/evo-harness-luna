# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Resolve the current battle safely and efficiently, then return control with the confirmed post-battle state.

## Returns when

Signal completion when the battle has ended and the resulting overworld or next battle state is confirmed.

## Instructions

Handle turn-based battles by inspecting the current screen and party state before choosing an action. For a routine wild encounter where escape is appropriate and RUN is available, select RUN directly using the visible menu layout; do not take unnecessary cursor steps. Advance battle messages only when needed, and verify that escape or the selected action actually completed before resuming overworld navigation. If escape fails or the encounter requires a different response, reassess the menu and battle state rather than repeating the same input.
