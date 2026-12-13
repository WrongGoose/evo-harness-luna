# Wild Encounter Escape Handler

Handles optional wild battles that interrupt travel: advances battle intro text, selects RUN, confirms the escape, and continues dismissing result text until overworld control is verified.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Escape the current optional wild encounter safely, verify the battle has ended, and return the current overworld location and status.

## Returns when

Return once overworld mode and current position are verified, or when escape is unavailable or the battle cannot be resolved safely.

## Instructions

Handle optional wild encounters by inspecting the current battle screen and advancing through the actual UI state. For a wild battle where escape is appropriate, advance the introduction if needed, navigate the command cursor to RUN based on its visible position, select it, then dismiss the escape message. Verify that battle mode has ended before returning control. Do not treat unchanged overworld coordinates during battle inputs as movement failure; coordinates are expected to remain fixed while the battle UI is active. If escape fails or the screen differs from expectations, inspect state and adapt rather than blindly repeating inputs.
