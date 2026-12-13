# Wild Encounter Escape Handler

Handles optional wild battles that interrupt travel: advances battle intro text, selects RUN, confirms the escape, and continues dismissing result text until overworld control is verified.

- kind: looping, at most 10 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Escape the current optional wild encounter safely, verify the return to overworld, and report the confirmed location and party state.

## Returns when

The wild encounter is escaped and the overworld position is verified, or the encounter cannot be safely fled and must be handed off.

## Instructions

Handle optional wild encounters with mode-aware actions. First verify whether the game is showing encounter narration, a battle command menu, escape-result text, or the overworld. Advance narration and result text with A, but do not interpret unchanged coordinates during battle as a movement failure. At the command menu, verify the cursor before selecting RUN; if escape fails, reassess the fresh battle state rather than assuming the encounter ended. After a successful escape, advance any remaining text and verify the return to overworld before resuming navigation. Do not issue overworld movement until overworld mode is confirmed, and pass the verified location back to the orchestrator.
