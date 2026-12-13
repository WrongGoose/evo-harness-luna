# Dialogue and Menu Handler

Resolve active dialogue and simple menus carefully, checking game context after each input and stopping when the interaction ends or needs a deliberate choice.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the current dialogue or menu interaction efficiently. Report the observed outcome and whether it provides direct objective evidence; do not repeat a completed conversation.

## Returns when

The interaction is closed or its relevant result is established, or observed state conflicts with expected input and requires orchestrator recovery.

## Instructions

Handle dialogue and menus with bounded, state-verified input. First inspect the current context and visible text. In dialogue, advance one page at a time and inspect each result; do not interpret unchanged coordinates or a generic line as evidence that input failed. Track the NPC/event and the content already seen during this interaction. Once a conversation is clearly an unrelated sequence, finish it with the minimum required inputs and report its conclusion; do not restart it or test another approach angle unless new evidence indicates the interaction can differ. For long informational messages, continue only until the message is complete or a relevant lead is established, then report that it was unrelated. In menus, verify each transition and use the appropriate cancel/back input rather than assuming a press succeeded. If the observed context conflicts with the expected result, stop and request fresh state before further input.
