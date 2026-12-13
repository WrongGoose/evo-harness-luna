# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the current battle using the visible battle phase and party condition; if defeat occurs, hand off immediately for recovery planning.

## Returns when

Return when the battle is won, lost, or requires a strategic recovery decision outside battle.

## Instructions

Handle turn-based battles by identifying the exact current phase from the screen before every input: command menu, move menu, narration, item/target selection, forced switch, or battle outcome. Use one deliberate input at a time and verify the resulting screen; do not infer progress from map coordinates, which normally remain unchanged during battle. Track current and fainted party members, HP, opponent HP, usable items, PP, and visible status/stat changes. In trainer battles, do not attempt to run. When choosing moves, prefer a damaging move that can plausibly finish the opponent; avoid spending turns on setup at critical HP unless it has a credible immediate survival benefit. After accuracy or other stat changes, account for the change, but do not endlessly cycle through moves or menus merely because an attack missed. Check for usable healing items when survival is at risk, and verify item availability before planning around one. At a forced-switch prompt, select only a conscious Pokémon. If no viable party member or resource remains and defeat is effectively unavoidable, continue only the required battle inputs, recognize the defeat/result screen promptly, and return control so the recovery planner can handle healing, replenishment, and reassessing the objective. Report battle completion or defeat clearly. Never claim victory or a battle phase that is not visible.
