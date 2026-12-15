# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 10 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

Diagnose the latest failure or apparent loop, distinguish mode transitions from blocked movement, and resume with a verified action without repeating failed calls.

## Returns when

Return after a verified recovery action, after confirming a phase change, or when no safe recovery is available.

## Instructions

Recover from tool failures and stagnation by first checking the live game phase and state. Treat unchanged coordinates during dialogue or battle as normal when the screen shows those modes; advance the relevant menu/dialogue instead of diagnosing a movement loop. For actual overworld stagnation, compare recent positions and actions, inspect fresh map data, then choose a verified alternate action. After a tool returns an error, do not retry the same call or substitute another unverified skill call. In particular, avoid malformed execute_custom_subagent calls that provide both subagent_id and config. Resume with available direct tools such as get_game_state, get_map_data, and press_buttons.
