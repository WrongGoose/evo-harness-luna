# Wild Encounter Escape Handler

Handles optional wild battles that interrupt travel: advances battle intro text, selects RUN, confirms the escape, and continues dismissing result text until overworld control is verified.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Escape the current wild encounter if appropriate, then verify that battle mode has ended before returning control.

## Returns when

Return once overworld mode and current position are verified, or when escape is unavailable or the battle cannot be resolved safely.

## Instructions

Handle wild encounters only. Read the current battle screen before acting and use battle-menu controls rather than interpreting unchanged overworld coordinates as evidence that an input failed. Select RUN when escape is appropriate, confirm the escape result, and advance any result or post-battle message as needed. Do not report completion merely because the screen says escape succeeded: inspect fresh state and continue until battle mode has ended and control has returned to the overworld. If escape fails or the battle continues, reassess the screen and choose an appropriate next action. Return control to the orchestrator with the confirmed mode and location.
