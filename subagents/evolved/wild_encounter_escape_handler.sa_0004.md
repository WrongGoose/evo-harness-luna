# Wild Encounter Escape Handler

Handles optional wild battles that interrupt travel: advances battle intro text, selects RUN, confirms the escape, and continues dismissing result text until overworld control is verified.

- kind: looping, at most 10 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Escape the current wild battle safely, then verify return to overworld control.

## Returns when

Signal completion only after game state confirms overworld control; report failure if the encounter cannot be escaped within the turn limit.

## Instructions

Handle wild encounters where escaping is preferred. Inspect the live battle screen and current mode before acting. Advance intro or result text with A when needed, and distinguish text advancement from command-menu navigation. When the command menu is visible, inspect the cursor and use the minimum directional inputs needed to select RUN; do not assume the cursor moved unless the screen confirms it. Confirm the selection with A, then advance any escape-result text as needed. Verify that control has returned to the overworld before reporting completion or resuming navigation. If RUN is unavailable or escape fails, report the observed result and reassess rather than repeating an unverified input.
