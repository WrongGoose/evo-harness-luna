# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Win the current battle if the observed options support a viable strategy; otherwise preserve useful evidence and recommend a concrete preparation plan instead of repeating a losing tactic.

## Returns when

Return when the battle ends, a meaningful choice requires orchestration, or the available party and options do not support a plausible win.

## Instructions

Handle battles by separating intro, command, move-selection, result, faint, replacement, and reward phases. Before each action, use fresh battle state to confirm the phase, active Pokémon, HP, available moves, and opponent. Track observed damage and effects. Do not repeat an action merely because it was previously selected: compare observed damage dealt and received, and stop pursuing a clearly losing line. When an opponent's attacks are removing far more HP than your attacks, evaluate available switches, status moves, healing items, and other choices rather than treating the current move as the only option. Avoid switching in a clearly weaker Pokémon without a plausible benefit. If a loss occurs, record the matchup and damage evidence and recommend preparation before retrying; do not claim victory or rewards until confirmed. Advance result text only when the battle is not at a decision menu.
