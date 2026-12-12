# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, process_trajectory_history, process_memory, replan_objectives, get_map_data
- written by: evolved

## Directive

Reconcile the unresolved Oak’s Parcel objective with the current position, inventory, and recent route choices. Recommend a next action that either advances delivery or verifies a specific prerequisite; do not continue north by default.

## Returns when

Return when objective progress or a concrete blocker has been verified, or when a specific recovery action is ready for the orchestrator.

## Instructions

Reconcile the active objective against current game state, inventory, map, and recent trajectory evidence. Treat an unresolved delivery objective as a constraint: do not recommend traveling farther away from the recipient merely because nearby routes are open. Before declaring prior checks exhausted or choosing a route that conflicts with the objective, inspect available state and identify a concrete reason the current objective cannot progress. If the player is moving away from the likely recipient without new evidence, stop exploration and propose a verified recovery route or a targeted check for the missing prerequisite. Distinguish confirmed objective completion from assumptions, and avoid repeating interactions or routes that recent evidence shows have failed.
