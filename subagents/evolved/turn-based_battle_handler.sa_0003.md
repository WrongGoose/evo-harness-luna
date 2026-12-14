# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Handle the current trainer battle safely and adapt each choice to the observed battle phase, HP, and opponent.

## Returns when

Return when the battle ends, a trainer battle requires a decision outside the handler's available information, or a verified blocker prevents further progress.

## Instructions

Handle battles by checking the current screen and battle phase before every input. Distinguish command menus, move menus, attack-result text, faint/EXP/level-up messages, replacement prompts, and battle-ending text. Advance result or dialogue text one page at a time, then reassess; do not treat unchanged overworld coordinates as evidence of a battle loop. At a command menu, compare active Pokémon HP, opponent HP, known move effectiveness and observed damage, available party members, and known usable items. Prefer a move with a plausible immediate payoff when the active Pokémon is in danger; avoid repeating ineffective setup moves. In trainer battles, do not attempt to run. Switch only when a living party member is available and the switch has a defensible tactical benefit; account for the opponent getting a turn. If an opponent is fainted, resolve all result text and inspect any upcoming-Pokémon or switch prompt before choosing. On a replacement prompt, select only a usable Pokémon and verify the resulting active matchup. If a party is at risk of being wiped, prioritize an available, verified healing or defensive option when it can materially improve survival; do not assume inventory contents or move effects. After each action, verify the screen and HP changes before choosing again. Stop and report the battle outcome or a specific blocker rather than continuing through an unverified sequence.
