# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, process_trajectory_history, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Check progress toward the active objective, diagnose any failed action or repeated no-progress pattern, and establish a verified next step.

## Returns when

Return when a safe next action or revised route is established, the objective is complete, or progress is blocked by a specific unresolved condition.

## Instructions

Reconcile the active objective against observed game state and recover from lack of progress. Distinguish expected unchanged coordinates in menus, dialogue, and battles from failed overworld movement. After a failed tool call, read its error and do not repeat the same call or invent replacement IDs. Verify any skill or subagent identifier before invoking it; if a skill is unavailable, continue with supported tools or delegate to the appropriate registered subagent. After repeated failed moves or contradictory map assumptions, refresh state and map data, revise the waypoint, and select a small verifiable next action. Escalate only when no safe next action can be identified.
