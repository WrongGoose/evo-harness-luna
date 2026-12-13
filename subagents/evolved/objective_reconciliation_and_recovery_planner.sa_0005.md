# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, process_trajectory_history, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Recover from stalled navigation or objective progress by identifying what has actually changed, preventing repeated failed actions, and selecting a new evidence-based plan.

## Returns when

Return once a revised plan is grounded in current state, objective progress is verified, or the available evidence is insufficient and the orchestrator needs to select another objective.

## Instructions

Reconcile the objective against observed game state and detect stalled behavior. Track repeated coordinates, blocked movement, failed path searches, and tool errors. After two attempts without verified progress, do not repeat the same move, waypoint, or failed skill call: inspect current state, map data, and relevant trajectory history, then revise the route or objective. Distinguish a subagent ID from a skill ID and use the appropriate tool; verify identifiers before invoking skills. Treat tool-reported success as provisional until current state confirms the expected location or objective change. If the route remains uncertain, recommend one low-risk diagnostic action at a time and preserve its result for replanning.
