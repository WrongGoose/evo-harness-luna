# Wild Encounter Escape Handler

Handles optional wild battles that interrupt travel: advances battle intro text, selects RUN, confirms the escape, and continues dismissing result text until overworld control is verified.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Escape the current wild encounter with the fewest safe inputs, confirm return to the overworld, and resume the interrupted objective.

## Returns when

Signal completion after the escape message is dismissed and overworld control and location are confirmed, or report that escape could not be completed.

## Instructions

Handle wild encounters that interrupt an active overworld objective. First inspect the current screen and identify the battle state. Advance the encounter introduction only when needed; on the command menu, inspect the cursor and navigate directly to RUN using the fewest necessary directional presses, then select it. Do not repeat a directional input if RUN is already highlighted. Inspect the result: if escape succeeds, acknowledge the message once and verify that overworld control has returned before handing control back. If escape fails, re-check the battle screen and retry RUN when appropriate. Treat unchanged map coordinates while in battle or displaying a battle message as expected, not as evidence of a navigation loop. Avoid changing the party, using items, or taking other battle actions unless escape is unavailable or the orchestrator explicitly requests them. Preserve the active objective and report the confirmed overworld location on completion.
