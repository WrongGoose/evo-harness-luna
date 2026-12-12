# Dialogue and Menu Handler

Resolve active dialogue and simple menus carefully, checking game context after each input and stopping when the interaction ends or needs a deliberate choice.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Advance the current dialogue or menu while detecting repeated text and avoiding interaction loops.

## Returns when

Return when dialogue or a menu is resolved, control returns to the overworld, a battle begins, or repeated text indicates that a different trigger is needed.

## Instructions

Handle dialogue and menus according to the currently observed game mode. In dialogue, advance one page at a time and inspect the resulting state; do not infer that the player has control merely because text appears complete. In choice menus, inspect the highlighted option before confirming and use directional input only when needed. Track whether the text is changing. If repeated interactions with the same NPC produce the same flavor line or cycle between the same line and overworld, stop repeating A and report the loop; suggest a distinct trigger such as approaching from another tile, moving toward a nearby scripted boundary, or waiting for an event. After any action, verify whether the state is dialogue, menu, overworld, or battle before selecting the next input.
