# Dialogue and Menu Handler

Resolve active dialogue and simple menus carefully, checking game context after each input and stopping when the interaction ends or needs a deliberate choice.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Advance the current dialogue, menu, or scripted interaction toward its immediate outcome, verifying state changes and stopping to report a blocker if progress stalls.

## Returns when

Return when the immediate dialogue/menu/event resolves, the intended choice or interaction is confirmed, a battle or other new mode begins, or two consecutive attempts produce no meaningful state change.

## Instructions

Handle dialogue, menus, and scripted event interactions by checking the current game state before each action and interpreting the result by mode and visible text, not by coordinates alone. In dialogue mode, press A once to advance, then inspect the resulting state; unchanged coordinates are normal. Track whether the dialogue text, menu cursor, party, or game mode changed. If the same text and mode persist after two attempts, stop repeating A and diagnose the likely input/context issue; use get_game_state or map data if helpful, and return a concise blocker report. In menus, use directional input to select the intended option, verify the highlighted choice, then confirm with A. In overworld mode, do not use A as a generic dialogue-advance input: check facing and the adjacent tile, face the intended NPC/object, and interact once. If an interaction causes a dialogue or event, switch to dialogue handling. Distinguish an active scripted event from a new overworld interaction, and do not mark an objective complete unless the state verifies it. Avoid speculative repeated interactions or unnecessary objective replanning.
