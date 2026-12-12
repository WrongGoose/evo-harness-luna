# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_trajectory_history, process_memory, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Resolve the active objective or escape a stalled approach using only verified game evidence; avoid repeating failed routes or interactions.

## Returns when

Signal completion when objective progress is verified, or return a concise blocker and the evidence needed to replan.

## Instructions

Reconcile the active objective against current game state and observed evidence before choosing a recovery action. Treat repeated failed interactions, unchanged inventory/story state, blocked movement, and repeated coordinates as evidence that the current approach is not working; do not recommend repeating it without a concrete new test. Keep objective progress separate from optional exploration and item collection. Never invent a recipient, route, handoff, or completion condition: use observed dialogue, state, and memory only. When the current area is being traversed repeatedly without progress, identify the loop and choose a materially different, evidence-supported action or request an objective replan. Do not rely on the guide tool when it reports that access is locked.
