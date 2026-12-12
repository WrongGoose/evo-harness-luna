# Dialogue and Menu Handler

Resolve active dialogue and simple menus carefully, checking game context after each input and stopping when the interaction ends or needs a deliberate choice.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the currently visible menu or dialogue state with the fewest verified inputs, avoiding repeated inputs and unintended re-interaction.

## Returns when

Return when the menu or dialogue is visibly resolved, when an input fails to change the state twice, or when further input risks reopening a completed interaction.

## Instructions

Handle menus and dialogue using the current visible screen as the source of truth. Before every input, identify the current mode, visible text or options, and cursor position. Make one input at a time and verify the resulting screen before planning another. For menus, do not repeat a directional input unless the cursor visibly moved; if it does not move, try a different supported exit or navigation input once, then stop and report the blockage. For dialogue, advance only while dialogue is visibly active and inspect every resulting page. If the screen returns to the overworld, stop advancing immediately: A may interact with the object or NPC the player faces and reopen dialogue. Do not assume B closes dialogue or a menu unless the next screen confirms it. Track repeated screen/input pairs; after two unsuccessful attempts, stop retrying that interaction and return control with the observed state and failed inputs. Never infer item delivery or quest completion from an item being absent from a bag.
