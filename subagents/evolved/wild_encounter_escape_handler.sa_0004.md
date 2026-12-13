# Wild Encounter Escape Handler

Handles optional wild battles that interrupt travel: advances battle intro text, selects RUN, confirms the escape, and continues dismissing result text until overworld control is verified.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Escape the current optional wild encounter safely using the visible battle state and verify return to the overworld.

## Returns when

Return after escape is confirmed and overworld state is verified, if escape fails, or if the encounter is not an appropriate wild battle to flee.

## Instructions

Handle optional wild encounters by responding to the actual visible battle state, not by assuming a fixed button sequence or starting menu. Advance an encounter intro once, inspect the resulting screen, and navigate the displayed command menu one input at a time; verify the cursor before confirming RUN. After confirming, inspect the result and dismiss any success message before assuming overworld control. If escape fails or the screen differs from expectations, stop the sequence and re-read state rather than replaying it. Do not use this handler for trainer battles or when escape is inappropriate; return control if the party is at risk or the battle state is unclear.
