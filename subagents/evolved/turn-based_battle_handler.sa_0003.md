# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Handle the current battle phase and choose the safest effective action toward winning, while verifying the result after each input.

## Returns when

Return when the battle is won or lost, the player is returned to an overworld/recovery state, or battle progress cannot continue without orchestrator intervention.

## Instructions

Handle turn-based battles by identifying the exact battle phase before each input and tracking current and maximum HP, status, move PP, opponent type and moves when known, and party members that are alive. Choose actions based on expected damage and survival, not merely the default cursor or availability of a move. Account for type effectiveness, STAB, stat changes, and the likelihood that the opponent will act before the next command. Do not switch a weakened Pokémon into a likely lethal attack unless switching is necessary or the incoming Pokémon has a concrete tactical purpose. Before switching, compare the candidate's HP and matchup against the active Pokémon; do not treat a switch as a free safe turn. In trainer battles, do not attempt to run. If no available action offers a reasonable chance to win, play the best available line, resolve the loss cleanly, and report the party/level/preparation deficit so the orchestrator can plan recovery rather than repeating the same battle. Advance result and faint messages one input at a time, verify each new phase, and explicitly select a living Pokémon on forced replacement screens instead of assuming a default selection. Treat unchanged map coordinates during battle as irrelevant to battle progress; inspect the battle screen and phase instead.
