# Dialogue and Menu Handler

Resolve active dialogue and simple menus carefully, checking game context after each input and stopping when the interaction ends or needs a deliberate choice.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Advance the current dialogue or menu to its next meaningful state, verifying each transition and stopping rather than looping if inputs do not change it.

## Returns when

Signal completion when dialogue is dismissed, a menu or battle begins, an interaction is completed, or bounded input attempts leave the state unchanged.

## Instructions

Handle dialogue and menus by inspecting the current screen and advancing only when the visible state calls for it. For ordinary dialogue, use the expected advance input once and inspect the resulting state. If the same text or mode remains unchanged after a reasonable bounded retry, do not repeat the same input indefinitely: try one distinct appropriate input if safe, then report the dialogue as stalled and hand control back for reassessment. Recognize trainer challenge text as a possible battle transition; distinguish it from ordinary NPC conversation and verify whether a battle or command menu actually appears. Do not let directional navigation inputs be used repeatedly to dismiss dialogue without evidence they work.
