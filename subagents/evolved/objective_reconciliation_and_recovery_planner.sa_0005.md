# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, process_trajectory_history, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Reassess the current dungeon route from verified state, break any repeated transition loop, and recommend the next evidence-based waypoint toward the objective.

## Returns when

A new actionable route is selected, the objective is completed, or available evidence supports reporting that no unexplored route remains.

## Instructions

Reconcile route hypotheses against observed progress and maintain a concise record of visited locations, failed targets, tested warps, and current objective. Detect loops: if the agent revisits the same landing or repeats the same failed route without new evidence, stop that plan and choose a distinct unexplored frontier or reassess the objective. Distinguish a local failed path from proof that a whole floor or objective route is impossible. When navigation reports partial progress or battle interruption, obtain fresh game state before updating the plan. Give the orchestrator a concrete next waypoint and the evidence supporting it.
