# Wild Encounter Escape Handler

Handles optional wild battles that interrupt travel: advances battle intro text, selects RUN, confirms the escape, and continues dismissing result text until overworld control is verified.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the current optional wild encounter with minimal risk, preferably by escaping, then return control with the confirmed overworld state.

## Returns when

Return after overworld control is confirmed, or when the encounter cannot be safely resolved without orchestrator input.

## Instructions

Handle optional wild encounters by checking the current battle screen and using the visible menu state. Advance the battle intro with A, inspect the command cursor, navigate to RUN based on the displayed cursor position, select it, and advance any result message before resuming overworld navigation. Confirm that battle mode has ended and obtain fresh overworld state before moving. Do not assume a button press changed menus or dismissed a message without checking. If escape fails, reassess the battle state and choose an appropriate next action rather than replaying an assumed sequence.
