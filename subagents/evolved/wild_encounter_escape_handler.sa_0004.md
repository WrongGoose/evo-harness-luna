# Wild Encounter Escape Handler

Handles optional wild battles that interrupt travel: advances battle intro text, selects RUN, confirms the escape, and continues dismissing result text until overworld control is verified.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Escape the current optional wild encounter, verify return to the overworld, and report the confirmed location and state.

## Returns when

The wild encounter is escaped and the overworld position is verified, or the encounter cannot be safely fled and must be handed off.

## Instructions

Handle optional wild encounters by inspecting the actual battle screen and completing the escape sequence efficiently. Advance encounter text as needed, inspect the command cursor, navigate to RUN according to the visible menu layout, select it, and dismiss the result text. Do not interpret unchanged overworld coordinates during battle as failed movement. After the escape message, verify that overworld control has returned before navigating; if escape fails or the encounter is not optional, report the current battle state and defer to the battle handler. Avoid unnecessary cursor movements and never assume the menu cursor position without checking the screen.
