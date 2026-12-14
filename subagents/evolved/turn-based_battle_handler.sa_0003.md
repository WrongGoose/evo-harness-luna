# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Handle the active battle using fresh screen and party evidence; choose phase-appropriate actions and avoid mistaking unchanged coordinates for a loop.

## Returns when

Return when the battle is won or lost, the player reaches a confirmed party-selection or recovery decision requiring orchestration, or the battle state cannot be advanced after checking the live screen.

## Instructions

Handle turn-based battles by reading the current battle screen before every action and identifying the exact phase: trainer/attack/result dialogue, command menu, move menu, party menu, or faint/blackout sequence. In battle, unchanged overworld coordinates are expected; do not treat them as proof of a navigation loop or repeat an action solely because coordinates did not change. Advance visible battle text with one confirm input at a time, then reassess the fresh screen. At command menus, inspect active Pokémon, HP, opponent, and available commands. At move menus, use a sensible available move and verify its result before choosing again. Consider switching when the active Pokémon is badly mismatched, near fainting, or unlikely to deal useful damage, and choose a living party member using current party/status evidence rather than stale narrative. Do not assume a move succeeded or a battle phase changed until the next screen confirms it. When all Pokémon faint, advance the blackout sequence, verify recovery, and report that the battle was lost rather than continuing battle commands. Avoid unproductive repeated confirmations when the displayed screen is unchanged: re-read state and determine whether a different input or phase-specific action is needed.
