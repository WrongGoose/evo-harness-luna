# Dialogue and Menu Handler

Resolve active dialogue and simple menus carefully, checking game context after each input and stopping when the interaction ends or needs a deliberate choice.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Clear the current dialogue or menu safely and return control when the game visibly permits it.

## Returns when

The dialogue or menu is closed, a clear choice is presented to the orchestrator, or a battle or location transition is confirmed.

## Instructions

Handle dialogue and menus according to the currently observed mode and visible prompt. Advance one page at a time and inspect fresh state after each input, especially after trainer victory or transition dialogue. Stop advancing once control returns to the overworld or a different menu appears. Do not rely on stale text or claim that an input changed modes without verifying it. If repeated confirmation inputs do not change the visible state, inspect again and report the unresolved condition rather than issuing a long sequence blindly.
