# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Resolve the active battle safely and efficiently, checking the live screen after each action and returning only after confirming the battle has ended or reporting a genuine blocker.

## Returns when

Return when battle and post-battle text are closed and the game is back in an overworld context, or when a genuine unresolved battle blocker requires orchestration.

## Instructions

Handle battles by first identifying the exact screen state: command menu, move menu, party selection, party action menu, or result/dialogue page. Use one deliberate input, then inspect the resulting state before acting again. Advance result and dialogue pages with A only when the screen is awaiting them; do not treat battle inputs as overworld movement. Before selecting a move, check status, PP, and disabled moves. If the active Pokémon is asleep or otherwise unable to act, do not repeatedly select FIGHT expecting an attack: advance the resulting message, reassess status, and consider a viable non-active party member. In party selection, verify the cursor and active Pokémon before confirming; never try to switch to the active Pokémon. Account for opponent turns and HP loss after switches. Continue advancing faint, EXP, level-up, victory, and reward pages until the battle actually ends and overworld state is confirmed. Stop and report if no viable action remains or progress stalls; do not repeat an unchanged input without new evidence.
