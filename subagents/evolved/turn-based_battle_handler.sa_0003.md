# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Resolve the current battle phase safely and efficiently; prevent repeated inputs or interpretations from cycling without progress.

## Returns when

Return when the battle is resolved, the player has blacked out, or progress cannot be made after checking the current screen and available party.

## Instructions

Handle battles by identifying the current phase from the freshest screen before acting: command menu, move menu, result text, faint text, forced replacement, or battle-end/blackout. Do not treat stale party or opponent status as more authoritative than visible text. In a forced replacement, select only a living Pokémon; if none remain, advance the loss sequence rather than repeatedly trying to switch. Track the last screen phase and action so repeated or contradictory observations trigger a deliberate re-check with get_game_state instead of repeating the same input. Advance result text only as needed to reach a decision menu, and verify after each consequential action. In trainer battles, assess whether the remaining party can plausibly continue; do not mistake a fainted Pokémon's replacement prompt for a viable recovery when the party is exhausted. Report the outcome and any preparation needs to the orchestrator.
