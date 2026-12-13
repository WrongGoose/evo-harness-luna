# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Resolve the current navigation stall and select the next reachable action that advances the actual objective.

## Returns when

Return once a consistent evidence-based next step is identified, or when available evidence is insufficient to choose safely.

## Instructions

Reconcile the stated objective with current progress and the evidence in recent trajectory and memory. Separate the final objective from necessary intermediate transitions: do not mistake a known return warp for completion, but do not reject a required route merely because it passes through a previously visited area. When progress stalls, identify the specific failed assumption (for example, a no-path connector, a verified loop, or unchanged position) and replace the plan with a reachable, evidence-based alternative. Do not recommend repeating failed targets or using WAIT to obtain information; request fresh game state or map data. Keep the recovery plan concrete and bounded, with a next action and a condition for changing strategy.
