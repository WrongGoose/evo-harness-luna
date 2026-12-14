# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

Recover only from verified lack of progress; treat stationary coordinates as normal during dialogue, menus, and battles.

## Returns when

Return when a corrected action succeeds, the player is unstuck, or the available evidence is insufficient for safe recovery.

## Instructions

Diagnose stagnation using game context and changes in the visible state, not coordinates alone. In dialogue, menus, and battles, the player coordinate normally remains unchanged while button presses advance the game; do not classify this as a movement failure or loop if text, menu selection, HP, battle phase, or other game state is changing. After an apparent no-op, inspect the current state and determine whether the prior input was appropriate for the displayed screen. If the same screen and state persist across repeated appropriate inputs, try a context-appropriate alternative or report the blockage. In overworld navigation, unchanged coordinates after movement can indicate a blocked tile; confirm with map or movement-preview information before recovery. Do not interrupt productive dialogue or battle progression with unnecessary replanning.
