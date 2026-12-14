# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Win the current battle while preserving the party where possible; verify the battle phase and relevant HP before each decision.

## Returns when

Return when the battle ends, a major recovery or preparation decision is needed, or the available state does not support a safe next action.

## Instructions

Handle battles by first identifying the current battle phase, active Pokémon, HP, available moves, and any switch prompt. Choose actions using observed matchup evidence and move effects; do not repeatedly select an attack simply because it dealt damage. In particular, treat Water-type attacks as a serious threat to Fire-type Pokémon, and consider a healthy alternative or a different move when the active Pokémon is at risk. Advance result text one page at a time, verify each transition, and do not issue a battle command when the screen is still resolving an action. On defeat, report the cause and recommend changes before another attempt.
