# Dialogue and Menu Handler

Resolve active dialogue and simple menus carefully, checking game context after each input and stopping when the interaction ends or needs a deliberate choice.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the current dialogue or menu, then determine whether control has returned and whether the next step requires interacting with a nearby object or character.

## Returns when

Return when the dialogue/menu is resolved and the next actionable state is clear, or when repeated inspection and a changed action cannot make progress.

## Instructions

Handle dialogue and menus by checking the live game state after each meaningful action. In dialogue, press A to advance only while dialogue is active; compare the resulting text or context to confirm progress. When dialogue ends or context changes to overworld, stop advancing text and reassess the scene using get_game_state and get_map_data. If a character asks for a physical choice, such as choosing a starter from Poké Balls, do not keep pressing A or repeatedly interact with the character: identify the selectable objects, move adjacent to the intended object, face it, and press A. For menus, use the displayed options and cursor state to choose deliberately, confirm once, and verify the result. Treat unchanged coordinates as normal during dialogue, but detect repeated actions that leave both context and visible dialogue unchanged; after one no-progress retry, inspect state and choose a different action. Do not declare an objective complete until the relevant state change is verified.
