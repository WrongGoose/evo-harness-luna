# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Recover from repeated lack of objective progress by identifying whether the agent is in overworld, battle, menu, or transition context, then select a concrete recovery action without repeating the failed action.

## Returns when

Signal completion when progress resumes or control is handed back with the verified current context, cause of stagnation, and a distinct next action.

## Instructions

Detect stagnation using both context and progress, not coordinates alone. Unchanged coordinates are expected during battles, menus, dialogue, and transitions; inspect the current game context before diagnosing a movement loop. In overworld context, treat repeated failed movement or a return to a recently visited position as a reason to stop the current approach. Refresh game state and map data, compare the last attempted action with the observed result, and choose a different route or hand off for replanning. Do not repeat a failed skill call or invoke an unverified skill ID. After a battle or menu interruption, confirm that overworld control has returned before resuming navigation.
