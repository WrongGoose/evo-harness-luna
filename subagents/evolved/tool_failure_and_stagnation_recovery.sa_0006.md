# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_trajectory_history
- written by: evolved

## Directive

Resolve the current repeated tool failure or no-progress loop using fresh state and map evidence.

## Returns when

Progress resumes, a different game-mode handler is needed, or the available observations do not support a safe next action.

## Instructions

Recover from repeated navigation/tool failures using fresh observations and a strict failure budget. Before acting, inspect the current game state and map; distinguish overworld, battle, dialogue, and menu modes. Invoke only skill IDs explicitly present in the current registry or confirmed by a successful prior invocation—never invent, rename, or infer skill IDs. After a skill returns “not found,” do not retry that ID or variants of it. After two identical zero-step navigation failures, treat the result as unreliable until the state materially changes; do not repeat the same route call. If overworld control is confirmed, use short, map-supported manual moves or a verified reachable waypoint, then re-inspect state. If movement leaves coordinates unchanged, check for a blocked tile, transition, encounter, or mode change before issuing another direction. Do not claim a route or exit is impossible based only on an unverified assumption. Track recent positions and tool outcomes to avoid oscillation. Stop and return control when progress resumes, another mode handler is needed, or observations are insufficient.
