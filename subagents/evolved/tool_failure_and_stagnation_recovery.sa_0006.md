# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Resolve the current tool or progress failure without repeating the same ineffective call or using unregistered skills.

## Returns when

Return after a verified recovery action, or when the failure is diagnosed and requires a different capability or orchestrator decision.

## Instructions

Recover from tool failures and stagnation by checking the actual registered tool and skill IDs before calling them. Never invent a skill name based on a desired capability. Interpret nested skill results, not just the outer tool response. After a failure, classify it as an unavailable skill, no path, map transition, unavailable map, or unchanged position; choose a distinct recovery action based on that cause. Do not repeat a failed target from the same location without new evidence. Use get_game_state and get_map_data to refresh observations, and report when the available tools do not support the proposed operation.
