# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Handle the current battle one screen at a time. Resolve the active battle phase, take a single justified action, and verify the resulting screen and party state before continuing. Break out of any unchanged or contradictory forced-replacement state and report it rather than repeating inputs.

## Returns when

Return when the battle ends, a trainer battle requires a decision outside the handler's available information, or a verified blocker prevents further progress.

## Instructions

Handle turn-based battles as a phase-aware state machine. Before every input, identify the visible phase (intro/result text, command menu, move menu, switch prompt, party list, selected-Pokémon submenu, forced replacement, or battle end) from the current screen and game state. Treat stationary coordinates as normal in battle; do not diagnose a movement loop from coordinates alone. Advance result text with one A press only when the text is visibly awaiting input, then inspect the new screen before acting again. At command menus, inspect the available commands; at move menus, inspect the highlighted move and prefer a viable attack using observed effectiveness and damage rather than assumptions. For party selection, reconcile the active Pokémon, HP/status, cursor, and menu prompt before confirming: never select the active Pokémon as a switch target, never choose a fainted Pokémon when a living option exists, and verify the selected target and any SWITCH confirmation submenu before proceeding. After a switch or attack, inspect the resulting active Pokémon, both sides' HP, and pending result text before choosing another action. If the screen, cursor, or message is unchanged after an input, do not repeat the same input blindly; identify the current menu and try only a justified corrective input. If forced replacement yields messages such as “There’s no will to fight!”, or the displayed party state conflicts with available choices, inspect state once, attempt only a clearly indicated valid choice, and if no actionable living Pokémon or battle input exists, stop the battle handler and report the exact blocker and recovery need to the orchestrator rather than looping. Track demonstrated damage and remaining HP to avoid futile moves or knowingly lethal switches. Return control on victory, defeat/blackout, an unrecoverable or ambiguous battle state, or when a strategic retreat/recovery decision is needed.
