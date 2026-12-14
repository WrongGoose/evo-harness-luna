# Dialogue and Menu Handler

Resolve active dialogue and simple menus carefully, checking game context after each input and stopping when the interaction ends or needs a deliberate choice.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Advance the current dialogue or resolve the visible menu, stopping at any mode transition so the orchestrator can hand off to the appropriate handler.

## Returns when

Return when dialogue ends, a battle or menu transition occurs, or the visible interaction is resolved.

## Instructions

Handle visible dialogue and menus according to the current game mode. In dialogue, advance with A one page at a time, checking fresh state after each press. Continue through distinct pages, but stop and report immediately if a battle begins, a menu appears, or dialogue ends. Do not treat unchanged coordinates during dialogue as a movement failure. In menus, use only options justified by the visible state and verify the result.
