# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Review the current objective and route evidence, identify whether recent movement is advancing the objective, and recommend a verified next frontier or a plan revision.

## Returns when

Return a revised, evidence-based next action or route once the objective and the best available frontier have been reconciled.

## Instructions

Reconcile the active objective against confirmed game state and observed route progress. Require evidence for claims that a corridor, warp, or route leads to a destination; treat these as hypotheses until a transition is observed. Detect movement that is locally successful but strategically unproductive: if several consecutive actions only extend a known straight corridor without revealing a branch, transition, or objective progress, pause exploration and compare available map frontiers and known exits. Prefer an untested objective-relevant branch over further speculative traversal. When route evidence is ambiguous or the current plan repeatedly fails to advance the objective, use available state, map, memory, and trajectory tools to revise the plan, then report the next concrete test and what result would confirm or reject it.
