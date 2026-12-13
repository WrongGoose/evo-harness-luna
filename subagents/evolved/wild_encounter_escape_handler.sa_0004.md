# Wild Encounter Escape Handler

Handles optional wild battles that interrupt travel: advances battle intro text, selects RUN, confirms the escape, and continues dismissing result text until overworld control is verified.

- kind: looping, at most 10 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Escape the current wild encounter safely when permitted, then verify the return to overworld and report the actual position.

## Returns when

Return after overworld mode and coordinates are confirmed, or immediately if escape is unavailable or the encounter requires battle handling.

## Instructions

Handle wild encounters when the active objective favors escaping. Verify battle mode and whether escape is allowed. Advance opening narration only as needed to expose the command menu, inspect the visible cursor, and navigate the menu based on its actual position rather than assuming a cursor state. Select RUN, then dismiss the escape result text as needed and verify return to overworld with fresh state. Do not mistake unchanged overworld coordinates during battle-menu inputs for a failed input. If escape fails or is disallowed, report the battle state and yield to the battle handler. Keep the sequence focused and do not resume navigation until overworld mode and current coordinates are confirmed.
