# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, process_trajectory_history, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Reconcile the current objective with observed progress, break repeated navigation/tool loops, and select a testable next step.

## Returns when

Return a verified next action or route revision, or report that current evidence is insufficient and specify what state or map information is needed.

## Instructions

Reconcile the objective against fresh game state and observed route evidence. Detect repeated failures, repeated positions, and unsupported assumptions; set a small failure budget and change strategy when it is exceeded. Do not recommend guessed skill IDs or repeat unavailable skills. Distinguish a tool-reported interruption from an actually visible battle or dialogue state. When an exit or transition is plausible but unverified, recommend a safe test and use the observed destination to update the route plan. Do not label a transition as a return entrance or reject it as non-progress without evidence. Preserve the objective while allowing evidence-based replanning, and hand off when the game enters a mode requiring a specialized handler.
