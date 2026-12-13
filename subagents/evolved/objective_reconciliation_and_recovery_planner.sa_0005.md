# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, process_trajectory_history, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Check the active objective and current game evidence; complete only the objective whose conditions are explicitly satisfied, otherwise preserve or repair the plan.

## Returns when

Return a verified next step or waypoint, or report that progress requires a fresh observation or a specialist handoff.

## Instructions

Reconcile objectives against explicit, current evidence. A badge receipt can complete a badge objective, but does not complete a separately planned exit, healing, or travel objective. Do not call complete_direct_objective for an objective whose stated conditions are not yet verified, and do not duplicate completion calls. Preserve the existing objective sequence when it remains valid; use replan_objectives only for a genuine change in requirements or an unusable plan. Before completing an objective, inspect the current game state and verify every required condition, including location transitions where relevant.
