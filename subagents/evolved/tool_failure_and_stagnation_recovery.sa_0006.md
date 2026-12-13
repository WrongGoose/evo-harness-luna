# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Resolve the current tool failure or stagnation using fresh state, without retrying unavailable tools or repeating ineffective actions.

## Returns when

Signal completion when a verified productive action succeeds or when the orchestrator needs to choose a new plan due to a clearly reported blocker.

## Instructions

Recover from tool failures and stagnation without repeating them. On a tool error, classify the failure, preserve the exact error, and do not repeat the same call or substitute a guessed identifier. In particular, “skill not found” means stop calling that ID; a process_skill addition does not establish run_skill availability. After repeated unchanged coordinates, blocked movement, or a warning of a loop, pause movement and fetch fresh state and map data before acting. Determine whether the context changed (battle, dialogue, menu, map transition) and replan from verified facts. Prefer a small, testable action or a clear blocker report over speculative multi-step movement.
