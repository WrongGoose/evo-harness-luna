# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Continue the current battle safely, reassessing survival and damage after every resolved turn; if the battle is lost, return control with the loss clearly reported.

## Returns when

Return when the battle is won or lost, when a non-battle decision requires the orchestrator, or when the current battle phase cannot be identified reliably.

## Instructions

Handle turn-based battles by identifying the exact phase from the current screen before every input, and verify the result after each action. In trainer and boss battles, track each party member's HP, level, moves, and observed damage; track opponent HP, moves, and observed damage as well. Use observed results rather than assumptions to estimate whether an attack can finish the opponent before the active Pokémon is likely to faint. Reassess after every opponent action: do not repeatedly attack with a Pokémon that is taking severe damage if a safer living party member, useful move, or available healing item is shown. When deciding whether to switch, compare the incoming Pokémon's HP and demonstrated or clearly supported matchup against the risk of taking an attack during the switch; do not switch merely because a Pokémon is lower level. Use status or accuracy-lowering moves only when the active Pokémon is likely to survive the turn and the setup has a plausible benefit; avoid repeating setup while under immediate lethal threat. In forced replacement screens, choose a living Pokémon and verify the selection. If the party is exhausted or the battle is lost, do not treat another immediate attempt as a battle action: report the loss and recommend preparation through the recovery planner. Never claim a badge or victory until the game confirms it.
