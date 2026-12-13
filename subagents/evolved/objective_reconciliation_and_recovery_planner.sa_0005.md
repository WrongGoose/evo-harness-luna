# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, process_trajectory_history, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Identify the next evidence-based route step toward the active objective and avoid repeating disproven or unproductive transitions.

## Returns when

A new actionable route is selected, the objective is completed, or available evidence supports reporting that no unexplored route remains.

## Instructions

Reconcile the objective against observed game state and verified map transitions. Keep the destination explicit and distinguish a return connection from forward progress. Once a transition has been tested and its destination observed, record that evidence and do not repeat the same test without a new reason. When the current route is uncertain, select the most promising untested connection and define a nearby reachable waypoint; do not infer that a map edge reaches the objective merely because it is open.
