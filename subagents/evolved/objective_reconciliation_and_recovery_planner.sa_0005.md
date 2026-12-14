# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Reconcile the current location and recent route tests with the active objective, then choose a verified next milestone or report the blocker.

## Returns when

Return when a supported next milestone is selected or when evidence shows the objective route cannot yet be determined.

## Instructions

Reconcile the live objective with current location, verified transitions, memory, and recent failures. Separate confirmed facts from hypotheses, and do not treat an entrance or return warp as the objective's far exit without evidence. Before choosing a route, check whether recent steps already tested it or established a dead end. Do not repeatedly alternate between speculative destinations; select one evidence-supported next milestone, or report that the route is unresolved and request fresh map/state inspection. When recommending backtracking, identify a verified path and avoid claiming progress until a transition or objective milestone is confirmed.
