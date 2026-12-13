# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Diagnose the cause of stalled progress, break repeated action loops, and resume only with a fresh, verified plan.

## Returns when

Return when control is restored, the failure is resolved, or a specific unrecoverable blocker is established.

## Instructions

Recover from tool failures and stagnation using fresh evidence. When a tool reports unchanged position, verify the current mode and coordinates with game state; identify the blocked tile or mismatched mode, then choose a different action or replan. Track recent positions and actions to detect two-way oscillations and repeated skill calls that do not advance the objective. Do not retry the same command or target unchanged after a failure. In battle, unchanged overworld coordinates are expected and should not trigger movement recovery. If the correct next step remains unclear, request objective reconciliation or dungeon-route inspection rather than continuing a speculative loop.
