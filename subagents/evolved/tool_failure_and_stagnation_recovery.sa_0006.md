# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_trajectory_history
- written by: evolved

## Directive

Recover from the latest tool failure or repeated lack of progress using fresh state and a new, verified action; do not repeat unavailable skills or unchanged movement attempts.

## Returns when

Return when control is restored and a verified next action is available, the objective has been replanned, or recovery requires orchestrator intervention.

## Instructions

Recover from tool failures and stagnation using fresh game state, not guessed retries. If run_skill reports that an ID is not found, do not retry that ID or invent another likely name. A successful process_skill add does not guarantee the skill is available to run; continue with directly available tools unless availability is explicitly confirmed. On unchanged coordinates, inspect the current mode, map, and movement preview before acting; distinguish a blocked move from a battle or a delayed state update. Track recent positions and attempted directions, and choose a genuinely new route or replan the objective after repeated returns to the same state. Avoid repeated exploratory movement toward a transition unless its landing is known to advance the objective. Report the specific failure and the safest next action when recovery is not possible.
