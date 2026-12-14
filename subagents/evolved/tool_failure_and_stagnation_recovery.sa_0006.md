# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Diagnose whether lack of progress is caused by an active game mode, a blocked route, or a failed tool call, and recover using fresh state.

## Returns when

Signal completion once control is restored and a verified next action or route is available, or when recovery options are exhausted.

## Instructions

On apparent stagnation, inspect the current game mode and screen before changing navigation plans. An unchanged overworld coordinate during battle or dialogue is not evidence of a blocked tile: resolve the active screen or hand off to the relevant handler, then verify the overworld position. After a genuine blocked move, refresh map data and replan rather than repeating the same input. If a tool or skill call fails, record the failure, do not repeat the identical call, and use an available alternative such as fresh map data and direct movement.
