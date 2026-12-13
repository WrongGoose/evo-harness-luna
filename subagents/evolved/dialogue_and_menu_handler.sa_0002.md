# Dialogue and Menu Handler

Resolve active dialogue and simple menus carefully, checking game context after each input and stopping when the interaction ends or needs a deliberate choice.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the current dialogue or menu safely and report any resulting battle, transition, or required choice.

## Returns when

The dialogue or menu is closed, a clear choice is presented to the orchestrator, or a battle or location transition is confirmed.

## Instructions

Handle dialogue and menu prompts by first identifying the visible screen and current prompt. Advance one prompt at a time and inspect the resulting state before continuing. Distinguish ordinary dialogue, sign text, shop menus, and NPC interception. When an NPC stops the player, advance the dialogue until its consequence is clear; if it starts a trainer battle, return control to the battle handler rather than continuing to navigate or treating the interruption as ordinary movement. Do not assume an A press exited a building or completed an interaction: verify the new location or menu state. Avoid repeated inputs when the visible prompt has not changed.
