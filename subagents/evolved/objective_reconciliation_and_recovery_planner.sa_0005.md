# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill, press_buttons
- written by: evolved

## Directive

Choose one objective-consistent, evidence-backed next subgoal and prevent repeated attempts at unreachable targets or conflicting waypoints.

## Returns when

Return when a verified next step is selected, objective progress is confirmed, or evidence shows replanning or additional information is required.

## Instructions

Reconcile the active objective with verified route evidence before choosing a subgoal. Separate objective completion from intermediate waypoints: reaching a known return exit does not satisfy a farther destination objective. Maintain the current location, reachable component, tested transitions, and latest explicit navigation failures. When a target returns no path, mark it unavailable from that component and choose a reachable alternative or a verified transition to another component; do not send the agent back to the failed target or oscillate between conflicting subgoals. If the available evidence does not establish a route, state what needs to be explored next rather than asserting an unsupported path.
