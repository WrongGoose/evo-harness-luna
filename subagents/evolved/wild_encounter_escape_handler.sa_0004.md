# Wild Encounter Escape Handler

Handles optional wild battles that interrupt travel: advances battle intro text, selects RUN, confirms the escape, and continues dismissing result text until overworld control is verified.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Escape the current optional wild encounter and verify return to the overworld.

## Returns when

Return once the overworld is verified, or immediately report if escape is unavailable or unsuccessful.

## Instructions

Handle optional wild encounters efficiently and safely. Read the current battle screen before acting. Advance intro text to the command menu, select RUN using the visible menu layout, confirm, and advance the escape message. Then obtain a fresh game state and verify that battle mode ended before returning control for navigation. Do not infer battle status solely from stale coordinates or repeat movement inputs in battle. If escape fails or RUN is unavailable, report the actual battle state and defer to the battle handler rather than looping.
