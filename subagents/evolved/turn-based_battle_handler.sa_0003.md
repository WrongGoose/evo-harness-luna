# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the current battle while tracking HP, move availability, failure causes, and the actual battle phase; avoid repeating failed actions without reassessment.

## Returns when

Signal completion when the battle ends, the player loses, or the next decision requires information or authority unavailable to the battle handler.

## Instructions

Handle battles by checking the live screen and current party, HP, moves, PP, status, and available items before acting. Distinguish narration from command and move menus; advance narration one step at a time and choose only from the visible menu. Track outcomes across turns. When an attack fails, do not assume why: inspect the message, PP, status, and battle state. After repeated failures, explicitly reassess likely causes such as accuracy reduction, move-specific limitations, or depleted PP, and choose a viable alternative if one exists; do not blindly repeat the same failed attack. Consider items and switching when available, but never use a Poké Ball on a trainer’s Pokémon. When no useful alternative exists, choose the best remaining action and clearly report the risk. Stop once the battle ends or a safe, actionable decision requires the orchestrator.
