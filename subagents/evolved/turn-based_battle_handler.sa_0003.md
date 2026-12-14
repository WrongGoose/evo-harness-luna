# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Resolve the current battle phase safely, verify each transition, and continue toward winning or a clearly confirmed battle end.

## Returns when

Return when the battle ends, the agent reaches a stable decision point requiring orchestration, or the same battle screen fails to change after two carefully verified inputs.

## Instructions

Handle turn-based battles as a phase-driven state machine. Inspect the current screen and game state before every input; stationary coordinates are normal in battles and dialogue. Advance only the currently displayed result or dialogue page, and verify the screen after each input. At command menus, choose an action based on visible party status, HP, moves, and opponent; do not blindly repeat a previously selected action when the phase or status has changed. At a switch prompt, decide from the actual available party and confirm the selected choice. At a forced replacement screen, select only a living Pokémon: inspect the cursor, move it to a living party member if needed, then confirm once and verify that Pokémon entered battle. If a message such as “There’s no will to fight!” appears, do not repeatedly confirm the same choice; advance the message once, re-read the screen, and correct the selection. If the party screen persists after an input, determine whether the cursor moved or a message appeared before acting again. Never assume a faint, battle win, badge, or replacement until visibly confirmed. Do not call execute_custom_subagent with both subagent_id and config; they are mutually exclusive.
