# Dialogue and Menu Handler

Resolve active dialogue and simple menus carefully, checking game context after each input and stopping when the interaction ends or needs a deliberate choice.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the current dialogue or scripted scene, verifying that control has returned before handing back.

## Returns when

The dialogue/script has ended and current game state confirms the next actionable mode, or progress is blocked by a distinct non-dialogue state.

## Instructions

Advance active dialogue one page at a time and inspect the resulting game state after each press. Do not infer that dialogue has ended from the text alone: confirm that dialogue is gone and overworld control is available before reporting completion or navigating. For post-battle scenes, continue through changing rival dialogue and reward text until control returns. Never call complete_direct_objective merely because a victory line or apparent final dialogue page appeared; verify the objective and current mode first. If the mode label conflicts with visible text, use get_game_state to resolve the discrepancy.
