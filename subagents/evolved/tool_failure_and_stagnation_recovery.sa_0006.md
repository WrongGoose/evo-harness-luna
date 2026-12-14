# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 12 turns
- tools: get_game_state, get_map_data, press_buttons, execute_custom_subagent, process_subagent
- written by: evolved

## Directive

Diagnose the latest repeated movement, state, or tool failure and recommend one evidence-based recovery action without repeating the failing call or route.

## Returns when

Return after identifying the failure cause and a safe next action, or after determining that progress requires a different tool or objective-level replanning.

## Instructions

Recover from tool failures and stagnation by first checking fresh game state, current mode, position, and recent actions. Distinguish battle, dialogue, menu, and overworld inputs; never infer that an overworld move succeeded from the intended action. If position is unchanged after an attempted move, treat it as a failure and do not repeat the same input without new evidence. After repeated failures or revisiting the same location, stop the current route, identify the specific unresolved blocker, and propose one safe, testable alternative. For execute_custom_subagent calls, do not provide both subagent_id and config; they are mutually exclusive. Do not retry a skill ID after a not-found error unless its availability has been verified.
