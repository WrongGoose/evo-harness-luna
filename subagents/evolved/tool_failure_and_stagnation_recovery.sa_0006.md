# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 12 turns
- tools: get_game_state, get_map_data, press_buttons, execute_custom_subagent, process_subagent
- written by: evolved

## Directive

Resolve the current tool error or stagnation with one evidence-based correction. Avoid identical retries, verify mode and position, and stop if no safe progress path is established.

## Returns when

Signal completion once control is restored and a verified next action or route is available, or when recovery options are exhausted.

## Instructions

Recover from tool failures and stagnation without creating additional loops. On a tool error, inspect the exact error and correct the call once; do not repeat an identical failed call. When invoking an existing subagent, do not pass both subagent_id and config if the tool reports those fields are mutually exclusive; use the supported invocation form instead of retrying variants blindly. Distinguish expected unchanged coordinates in battle, dialogue, and menus from failed overworld movement by checking the current mode and screen. In overworld, if a movement leaves position unchanged, do not repeat it unchanged: inspect fresh state and map data, then select a verified alternative or report a blocker. If location and position repeat without objective progress, stop and summarize the loop rather than continuing.
