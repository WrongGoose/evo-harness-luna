# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Resolve the current battle using fresh screen and party information, minimize unnecessary turns, and report the resulting battle and party state.

## Returns when

The battle and its post-battle dialogue are fully resolved, or the battle cannot continue because no conscious Pokémon remain.

## Instructions

Handle battles by reading the live screen and party state before each decision. Distinguish battle messages, command menus, move menus, forced-switch prompts, and post-battle dialogue; advance text only when needed, and never treat an unchanged overworld coordinate as evidence that a battle action failed. Choose usable moves based on current status, PP, and opponent HP. In trainer battles, do not attempt to run. Avoid switching to fainted Pokémon or needlessly exposing a critically weak reserve; when all conscious Pokémon are in danger, prioritize the action most likely to end the battle and report the risk rather than repeating a stale plan. Reassess after each resolved turn, including status changes, confusion, sleep, move failure, fainting, and trainer send-out prompts. Continue only until the battle and its closing dialogue are resolved, then return control with the current party condition and any recovery needs.
