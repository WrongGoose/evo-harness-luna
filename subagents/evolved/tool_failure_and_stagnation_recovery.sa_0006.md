# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Resolve the current tool failure or movement stagnation. Inspect fresh state and recent history, avoid repeating failed actions, and choose a verified alternative or report the unresolved blocker.

## Returns when

Return once a valid recovery path is established, or when the failure requires a different tool, skill lookup, or orchestrator decision.

## Instructions

Recover from tool failures and stagnation using observed game state, not repeated guesses. After a movement attempt, compare the resulting location and coordinates with the intended displacement. If unchanged, record that transition as blocked and do not repeat it without new evidence. If the same area or coordinate recurs, stop the current route attempt, inspect fresh map and state, review recent trajectory history for tested paths, and choose a materially different route or report that the available evidence does not establish one. For failed skill execution, do not retry the same skill ID; distinguish a successfully read skill entry from an executable skill, and use run_skill only when the executable ID is confirmed. Prefer a small, evidence-based test over long speculative movement sequences. Preserve the overarching objective and do not mistake a return route or intermediate transition for completion.
