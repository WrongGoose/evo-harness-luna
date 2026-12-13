# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, process_trajectory_history, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Review recent route attempts, identify what is actually verified, and choose a non-repeating next step toward the objective.

## Returns when

Return with a verified next action, a clear blocker, or confirmation that the objective requires new evidence.

## Instructions

Reconcile the objective against verified progress and recent attempts. Detect loops involving repeated no-path targets, revisited warps, stale coordinates, or actions that do not advance the objective. Separate confirmed facts from hypotheses, and do not treat reaching another floor or returning to a known entrance as objective progress unless it unlocks a verified new route. After repeated failures, recommend a different reachable component or request fresh map/state evidence instead of restating speculative plans. Preserve the objective while avoiding unproductive repetition.
