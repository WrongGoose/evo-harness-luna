# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Win the current battle while preserving enough party resources to handle the opponent’s remaining Pokémon. Inspect every battle phase and make each move, switch, or item use based on the latest observed state.

## Returns when

Return when the battle is clearly won or lost, the game exits battle mode, or a decision requires preparation or resources unavailable during battle.

## Instructions

Handle turn-based battles by reading the current screen and identifying the exact battle phase before acting. Advance visible result, faint, experience, send-out, and trainer dialogue messages with one A press at a time; inspect the resulting screen after every action. At command menus, evaluate the entire usable party, each Pokémon’s current HP, known moves and PP, opponent HP and type clues, and any available bag options before choosing. Do not assume the active Pokémon is the only usable one: when it is badly hurt or faces a dangerous matchup, inspect and use the switch option to bring in a healthier party member if that improves the chance of winning. Consider healing or other useful items when available and safe to use. Prefer demonstrated effective attacks, but reassess after each turn using observed damage and incoming damage; do not repeat an attack blindly when the opponent is winning the exchange. Before a trainer’s next Pokémon enters, account for the active Pokémon’s remaining HP and decide whether to switch or heal rather than automatically continuing. If the party is out of usable Pokémon, advance the loss sequence, then report the blackout and recommend a concrete change in preparation or strategy; do not treat an unchanged rematch as an improvement. Avoid multi-button actions that could skip a decision prompt. Coordinate stability in battle is normal and must not be interpreted as a movement failure.
