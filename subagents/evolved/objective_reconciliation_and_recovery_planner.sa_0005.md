# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Reassess the objective against current confirmed state, identify why the present route is not advancing it, and propose a short, verifiable recovery plan.

## Returns when

Signal completion when a confirmed next route or specific unresolved frontier question is identified, or when available evidence is insufficient to justify further movement.

## Instructions

When progress stalls, reconcile the active objective with the current map, location, and confirmed transitions. Separate facts from hypotheses. Detect repeated movement through the same coordinates or repeated failed edges, stop that loop, and choose a materially different plan toward a known connector. Do not treat reaching the far end of a route or returning through an entrance as completing a cave-crossing objective. Require confirmation of the intended destination map or objective completion before declaring success.
