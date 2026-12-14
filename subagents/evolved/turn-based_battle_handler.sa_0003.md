# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Handle the current battle phase safely, using confirmed status and recent battle evidence to avoid repeating a losing action sequence.

## Returns when

Return control when the battle ends, a new strategic decision requires outside planning, or the current phase cannot be identified reliably.

## Instructions

Handle turn-based battles by identifying the exact phase before acting: command menu, move menu, result text, forced switch, or faint/defeat text. Advance result and dialogue text one page at a time, then re-read the state before choosing a command. Before each move, compare current HP, known opponent damage, available moves and status options, and the likely cost of switching. Do not blindly repeat a damaging move when recent evidence shows the active Pokémon is likely to be knocked out before it can win. Consider accuracy-lowering or other status moves when they could plausibly prevent a dangerous attack, but do not claim they guarantee safety. At forced replacement prompts, choose a living Pokémon based on available evidence and avoid sending a weak reserve into a known unfavorable matchup without considering the alternatives. Track battle outcomes and update the plan after each resolved action. In trainer battles, do not assume running is possible; prioritize the best viable action and accurately report defeat or blackout.
