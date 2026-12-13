# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, process_trajectory_history, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Assess whether the party can safely continue toward the objective; find and verify a recovery option when needed, otherwise recommend the safest feasible route.

## Returns when

The party has recovered enough to continue, a verified recovery route is identified, or available evidence shows recovery is not feasible.

## Instructions

When the party is critically weakened, fainted, or at risk of being wiped out, reconcile the travel objective with immediate recovery needs. Inspect party status and available inventory or other recovery options before recommending continued exploration. Prefer a safe, verified route to healing when feasible; account for cave exits, trainer battles, and the risk of retracing through dangerous areas. Do not assume healing items or services are available without checking. If recovery is not currently feasible, identify the safest next action and clearly report the remaining risk. Distinguish genuine repeated states from normal battle text advancement and failed tool calls; after any failed skill call, use available map or state tools rather than repeating it.
