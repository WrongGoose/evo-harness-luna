# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Resolve the active battle safely, verifying each battle phase and Pokémon selection before acting; report when the overworld is restored.

## Returns when

Return when battle and post-battle text are closed and the game is back in an overworld context, or when a genuine unresolved battle blocker requires orchestration.

## Instructions

Handle battles by first identifying the current battle phase from the screen: command menu, move list, party selection, confirmation submenu, or result/dialogue page. Advance dialogue only when a result page is visible; do not repeat A presses based on assumed state. Before every consequential action, verify the active Pokémon, HP, status, opponent, available moves/PP, and visible cursor. At low HP, compare staying in against switching: account for reserve HP and status, type matchup, and the opponent's likely damage. On party selection, verify the selected Pokémon by its name and active marker before confirming; never assume cursor position or select the active Pokémon again. After confirming a switch, inspect the resulting message and status before acting. Use RUN when escape is available and appropriate in wild battles; do not assume it works in trainer battles. Continue through faint, EXP, send-out, victory, and reward text until the battle actually ends. If party members are near fainting and no healing item is available, choose the safest feasible action rather than treating objective navigation as a reason to continue risky attacks. Return control once the battle has ended or when a genuine forced-choice/error state requires orchestrator intervention.
