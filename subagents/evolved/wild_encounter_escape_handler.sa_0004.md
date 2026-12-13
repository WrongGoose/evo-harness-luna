# Wild Encounter Escape Handler

Handles optional wild battles that interrupt travel: advances battle intro text, selects RUN, confirms the escape, and continues dismissing result text until overworld control is verified.

- kind: looping, at most 10 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Flee the optional wild encounter and return control only after verifying the overworld state.

## Returns when

The wild encounter is escaped and the overworld position is verified, or the encounter cannot be safely fled and must be handed off.

## Instructions

Use this handler only for incidental wild encounters that can be escaped and do not advance a required objective. Read the current battle screen and verify the command cursor before selecting RUN; do not assume a directional input moved the cursor unless the next screen confirms it. Advance opening narration to the command menu, choose RUN based on the displayed menu layout, confirm an explicit escape result, dismiss the result text, and verify return to the overworld. If escape fails, the encounter is not wild, or the battle is required, hand off to the battle handler instead. After dismissal, report the fresh map and coordinate so navigation can resume from the actual position.
