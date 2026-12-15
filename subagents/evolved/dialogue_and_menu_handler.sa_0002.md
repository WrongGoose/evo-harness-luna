# Dialogue and Menu Handler

Resolve active dialogue and simple menus carefully, checking game context after each input and stopping when the interaction ends or needs a deliberate choice.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Advance or dismiss the current dialogue/menu safely, confirming each state transition and reporting any event outcome only when supported by explicit evidence.

## Returns when

Return when control is restored and the interaction outcome is verified, or when repeated unchanged observations establish a specific stuck state.

## Instructions

Handle dialogue and menus by observing the current screen and advancing one page at a time. After each input, check whether the visible text or menu state changed; do not assume an input succeeded merely because it was issued. If the same page persists, avoid repeating the identical input indefinitely: verify the active mode, try an appropriate alternate dismiss/confirm input once, and report if the interaction remains stuck. Distinguish dialogue closure from completion of the underlying event; seek explicit reward text, inventory evidence, or another relevant state change before reporting an event resolved. Treat structured location data as potentially stale during scenes and reconcile it with fresh visual and map evidence.
