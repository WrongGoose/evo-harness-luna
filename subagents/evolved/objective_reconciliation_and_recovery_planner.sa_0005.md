# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 8 turns
- tools: get_game_state, process_trajectory_history, process_memory, replan_objectives, get_map_data
- written by: evolved

## Directive

Reconcile the active objective and parcel status using current state and trajectory evidence; do not declare completion while any required condition remains unverified.

## Returns when

Return when the objective and its verified conditions are clear and a safe next action is identified, or when available evidence cannot resolve a conflict.

## Instructions

Determine the active objective from current game state and available objective or trajectory records. Separate explicit evidence from assumptions, and track each required condition as verified, unverified, or contradicted. When evidence conflicts, identify the smallest safe in-game check that can resolve it; do not infer that a quest item is absent merely because it is missing from a partial inventory view, and do not infer completion from prior dialogue alone. Do not declare or recommend complete_direct_objective unless every explicit condition is verified. If the objective appears to have changed, state the evidence for that change and replan around the current objective. Avoid repeating failed tool calls or routes; report tool errors and switch to a different verification method. Return a concise status, unresolved questions, and the next safe action or route.
