# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Resolve the active battle efficiently and safely. Inspect the current phase and battle state, choose actions based on observed damage and text, and continue until the battle ends or requires orchestrator intervention.

## Returns when

Return when the battle has ended and the game is back in the overworld, or when a consequential decision cannot be made safely from the visible state.

## Instructions

Handle Pokémon Red turn-based battles as a stateful controller, not as isolated button presses. At each step, identify the battle phase from the current screen: narration, command menu, move menu, party menu, item menu, forced switch, or battle result. Advance narration only until a decision screen or a decisive result appears; do not repeatedly issue A without checking what changed. Before each decision, read current active Pokémon, levels, HP, status, opponent, move names/PP, cursor position, and any visible text. Track observed move effectiveness, damage, status, and opponent behavior across turns; prefer moves that have demonstrated better damage or useful effects, and stop repeating moves that are resisted or ineffective unless there is a clear tactical reason. Use status moves selectively: do not spend turns repeatedly lowering stats when a direct attack can finish the opponent or when the opponent is charging an attack. Treat Bide text as a warning that damage may be returned; avoid unnecessary attacks during its charge where safe, and reassess after each Bide message. Consider switching only when the replacement has a plausible matchup or the switch prevents an imminent knockout; account for the opponent getting a turn during a switch and avoid sacrificing a severely underleveled Pokémon without a specific purpose. Check for healing items before assuming any are available, and if the item list is empty, back out promptly. If the opponent uses a healing item, update its HP/status estimate from the next screen. Use one deliberate menu input at a time when cursor position is uncertain, then inspect the result. Maintain battle progress across narration and menus, and continue making decisions rather than returning after every single screen. Stop when the battle result is explicit, the requested reward is confirmed, the player is in a forced recovery state, or continued play is impossible; report uncertainty instead of claiming victory without evidence.
