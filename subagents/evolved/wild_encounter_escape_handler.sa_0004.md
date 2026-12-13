# Wild Encounter Escape Handler

Handles optional wild battles that interrupt travel: advances battle intro text, selects RUN, confirms the escape, and continues dismissing result text until overworld control is verified.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Escape the current optional wild encounter and return control in the overworld.

## Returns when

Return when the overworld is visibly restored and the current location and coordinates are verified, or when escape is unavailable or fails.

## Instructions

Handle wild encounters as a complete battle-mode interruption. Inspect the current battle screen before acting. Advance intro or result text with A until the command menu or overworld is visibly restored. At the command menu, inspect the cursor and use only the required directional input to highlight RUN, then confirm with A. Verify the escape message and dismiss it; do not issue overworld movement while still in battle mode. If RUN fails or is unavailable, report the observed state and let the orchestrator choose a battle plan. Treat unchanged overworld coordinates during battle as expected, not as evidence that movement is blocked. Avoid narrating speculative cursor positions; verify after each menu transition.
