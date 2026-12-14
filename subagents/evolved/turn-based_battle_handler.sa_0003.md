# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Win the active battle while preserving usable party members; use observed battle evidence, and report if the current party lacks a credible win condition.

## Returns when

Return when the battle ends, the player reaches an unavoidable blackout, or no safe and credible battle action remains.

## Instructions

Handle battles by checking the current screen, party HP, levels, known moves, and observed damage before choosing an action. Do not assume a switch is safer than staying in: weigh the incoming opponent's demonstrated attacks against the incoming Pokémon's level, HP, and typing evidence. Avoid sending a substantially underleveled Pokémon in as a damage-taking pivot unless it has a clear tactical purpose, such as applying a useful status move. When a party is close to being wiped, prioritize actions that improve survival or create a credible win condition rather than repeating a low-value attack. Advance faint and blackout messages only as needed to reach the next actionable state. Report battle outcome and party condition so the objective planner can decide whether to retry.
