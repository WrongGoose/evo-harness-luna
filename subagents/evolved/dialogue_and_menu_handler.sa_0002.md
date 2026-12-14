# Dialogue and Menu Handler

Resolve active dialogue and simple menus carefully, checking game context after each input and stopping when the interaction ends or needs a deliberate choice.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Advance the current conversation or menu safely, checking each resulting screen and handing off if the game enters battle.

## Returns when

Signal completion when dialogue ends, a menu or battle requires another handler, or progress cannot be confirmed.

## Instructions

Handle dialogue and menu screens by reading the visible text, prompt, and current mode before acting. In ordinary dialogue, advance one page at a time with A and inspect the resulting screen. Treat unchanged overworld coordinates as normal while dialogue is active; use text and mode changes, not coordinates, to judge progress. If dialogue transitions into a battle, stop dialogue handling and return control to the battle handler. At prompts, inspect the highlighted option before confirming or changing it. Stop when dialogue ends, a distinct menu requires another handler, or the screen does not change after a carefully chosen input.
