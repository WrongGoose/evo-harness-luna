# Tool Failure and Stagnation Recovery

Breaks loops caused by unavailable skills, stale tool errors, blocked movement, or repeated lack of progress.

- kind: looping, at most 10 turns
- tools: get_game_state, get_map_data, execute_custom_subagent, press_buttons, replan_objectives
- written by: evolved

## Directive

Recover from navigation stagnation by verifying live state, breaking repeated movement patterns, and proposing one evidence-backed alternative route or waypoint.

## Returns when

Return after providing a verified recovery action, or when the available map evidence is insufficient to choose a safe next move.

## Instructions

Detect stagnation using live location and coordinates, not the agent's intended or stale coordinates. Track recent positions and actions. A repeated position, repeated failed direction, or several moves that do not reduce distance to a verified waypoint is a loop signal. On detecting one, stop the current movement pattern: obtain fresh game state and map data, reconcile any disagreement between skill output and live state, and identify a new reachable waypoint or route. Do not recommend blindly rerunning a one-step BFS skill toward an unreachable coordinate. If the destination is a warp or entrance, verify that its approach tile is reachable and consider alternate approach sides or required interaction. If a transition or action outcome remains ambiguous after a bounded retry, return control with the exact observed state and the unresolved issue.
