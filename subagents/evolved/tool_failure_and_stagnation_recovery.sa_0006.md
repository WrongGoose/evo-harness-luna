# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Break the current no-progress loop by verifying state, identifying what has already been tested, and choosing a distinct evidence-based route or transition.

## Returns when

Return after establishing a verified new position or transition, or after reporting that no distinct evidence-supported action remains and objective replanning is needed.

## Instructions

Detect lack of progress using verified location, mode, and recent actions. If two consecutive actions fail to change position or reveal new information, stop repeating the same movement, wait, dialogue, or BFS target. Call get_game_state and inspect recent trajectory history to resolve stale-state or tool-result mismatches. Then choose a materially different action supported by current evidence: a reachable alternate waypoint, an untested transition, a necessary floor change, or objective reconciliation. Maintain a brief record of failed targets and tested transitions for the current exploration. Do not interpret a navigation skill's success flag alone as proof of arrival; verify the resulting game state.
