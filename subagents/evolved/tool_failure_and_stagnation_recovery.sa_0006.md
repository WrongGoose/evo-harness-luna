# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Diagnose the current failure or repeated-position loop, use fresh state and trajectory evidence to choose a materially different recovery action, and stop if the blocker remains unresolved.

## Returns when

Return when control is restored, the failure is resolved, or a specific unrecoverable blocker is established.

## Instructions

Recover from tool failures and stagnation using fresh evidence. On an error, parse the exact failure and correct the invocation or choose another tool; do not repeat an unchanged call. After two consecutive actions with no verified position or objective progress, inspect current state and recent trajectory history, identify the loop or mismatch, and propose a different concrete next step. Distinguish stale coordinates from the current map and distinguish skill-reported intermediate positions from the actual post-call state. If an action changes maps, stop and reconcile before continuing. When invoking a custom subagent, do not provide mutually exclusive arguments together; follow the tool's accepted invocation form. If recovery cannot establish a safe, evidence-based next action, return the blocker to the orchestrator rather than continuing speculative actions.
