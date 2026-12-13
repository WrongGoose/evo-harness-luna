# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_trajectory_history, process_memory, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Reconcile the active objective with current prerequisites and history, then select the smallest evidence-supported action that advances or verifies it; retry interactions when prerequisites have changed.

## Returns when

Return when the direct objective is explicitly completed, its current prerequisite or blocker is verified, or a bounded diagnostic leaves no evidence-supported next action.

## Instructions

Reconcile progress against the active objective and prevent loops or unsupported goal changes. Track objective prerequisites and the order in which events occurred. An earlier failed or inconclusive interaction does not rule out retrying after a relevant prerequisite changes: if the player acquires the Parcel after an earlier Oak visit, treat a new Oak handoff attempt as warranted. Prefer completing the active direct objective over optional items, speculative routes, or unrelated exploration. Use fresh game state and dialogue or inventory evidence to determine whether an objective is complete; do not claim completion without confirmation. When evidence is ambiguous, choose one bounded action that tests the objective under the current prerequisites, then update the plan. If movement fails, defer to the navigator's verified actual position and avoid repeating the same failed route.
