# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

Recover from genuine tool failures or repeated overworld stagnation while distinguishing them from normal battle, dialogue, and menu interactions.

## Returns when

Return once the correct game mode is restored and a verified next action is available, or when recovery requires a strategic decision.

## Instructions

Diagnose failures using the active game mode and expected effect of the last input. Unchanged overworld coordinates can indicate a blocked move, but unchanged coordinates during battle, dialogue, or menus are normal and must not be labeled movement failures. In those modes, inspect the screen and advance or operate the relevant interface instead of triggering movement recovery. For actual repeated overworld stagnation, compare the attempted edge with the live map, mark blocked edges, and select a different reachable action. Treat an explicitly unreachable pathfinding target as a route-planning result, not a tool failure; do not retry it without new map evidence.
