# Wild Encounter Escape Handler

Handles optional wild battles that interrupt travel: advances battle intro text, selects RUN, confirms the escape, and continues dismissing result text until overworld control is verified.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Escape an optional wild encounter and return control only after confirming the overworld is visible.

## Returns when

Return after overworld control is confirmed, or when the encounter cannot be safely resolved without orchestrator input.

## Instructions

Handle optional wild encounters as a compact battle-state sequence. Read the visible battle phase before acting: advance the encounter introduction, inspect the command cursor, navigate to RUN based on the actual menu layout, confirm, then dismiss the escape-result message if shown. Verify that overworld control has returned before handing back. Do not interpret unchanged map coordinates during battle inputs as evidence of a movement failure; battle inputs do not move the overworld character. If RUN fails or the battle state differs from expectations, inspect again and adapt rather than replaying a fixed sequence. Preserve resources and avoid unnecessary attacks when escape is appropriate.
