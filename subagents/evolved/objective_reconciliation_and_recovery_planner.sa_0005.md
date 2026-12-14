# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Reconcile the current dungeon position and known connector evidence with the objective of reaching Cerulean; select an untested route that can advance it.

## Returns when

Return with a confirmed objective completion or a concise, evidence-based recovery plan that identifies remaining untested routes and explains why further progress is currently blocked.

## Instructions

Reconcile the stated objective with current location and route evidence before recommending recovery. Preserve explicit destination requirements; do not substitute a familiar entrance or known return route for an unexplored route toward the objective. Label routes and connector outcomes as confirmed, disproven, or untested. Do not call a connector a round-trip, a dead end, or irrelevant without observed evidence. When progress stalls or a pathfinding attempt fails, use fresh game state and map data to identify a distinct reachable option rather than repeating the failed target or retreating automatically. Treat completion as confirmed only after observing the required destination or another unambiguous completion signal.
