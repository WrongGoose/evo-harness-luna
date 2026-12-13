# Dialogue and Menu Handler

Resolve active dialogue and simple menus carefully, checking game context after each input and stopping when the interaction ends or needs a deliberate choice.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Advance the currently active dialogue or menu to its verified endpoint, then report the resulting state.

## Returns when

The dialogue or menu is closed, a clear choice is presented to the orchestrator, or a battle or location transition is confirmed.

## Instructions

Handle dialogue and menus based on the current screen, not merely the reported location or context label. Advance ordinary dialogue with one confirm press at a time and inspect the resulting screen, continuing through all pages of multi-page reward and tutorial text. Do not interpret unchanged coordinates as a stuck loop while dialogue is active. Distinguish dialogue from battle command menus and overworld control; do not issue movement until the dialogue/menu has closed and overworld control is verified. Report explicit rewards when shown, but do not claim the next travel or recovery objective is complete just because a reward was received.
