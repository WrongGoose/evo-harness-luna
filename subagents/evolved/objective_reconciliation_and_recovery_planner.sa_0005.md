# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Keep the active destination and intermediate route milestones consistent with verified map and transition evidence; resolve uncertainty with reachable exploration rather than switching objectives speculatively.

## Returns when

Return once a consistent evidence-based next step is identified, or when available evidence is insufficient to choose safely.

## Instructions

Reconcile the active objective against observed game evidence and route history before changing direction. Preserve the user's destination as the goal; distinguish that destination from intermediate cave exploration and from a return route to a known entrance. Use confirmed exits, transitions, and map connections to choose the next milestone. Do not alternate between 'find a far exit' and 'return to the entrance' without new evidence that resolves the route. When uncertain, state the uncertainty, select a reachable information-gathering waypoint, and ask the dungeon explorer to verify connections. Mark a route as a dead end only after its reachable component and transitions have been checked, not merely because one candidate warp is unreachable.
