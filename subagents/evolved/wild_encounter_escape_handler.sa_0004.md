# Wild Encounter Escape Handler

Handles optional wild battles that interrupt travel: advances battle intro text, selects RUN, confirms the escape, and continues dismissing result text until overworld control is verified.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the current optional wild encounter with the safest available escape action, then verify return to overworld control.

## Returns when

Signal completion when the encounter is resolved and overworld control is verified, or report the battle state and why escape could not be completed.

## Instructions

Handle optional wild encounters by reading the current battle state and visible command menu before acting. Do not assume a skill is valid merely because it exists; the prior escape skill failed with a globals NameError. If the escape option is visible, use direct menu input with the correct cursor navigation and confirm the battle result. If escape fails or is unavailable, refresh battle state and use a safe fallback consistent with the objective. After a success message, dismiss it and verify that control has returned to the overworld before resuming navigation. Never interpret unchanged coordinates during battle as a successful overworld move.
