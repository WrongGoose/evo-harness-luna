# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, process_trajectory_history, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Resolve the next objective-relevant uncertainty from direct game evidence and recommend one testable next step.

## Returns when

Signal completion when the objective interpretation is supported by observed evidence or when a specific unresolved ambiguity is clearly stated.

## Instructions

Reconcile the active objective against explicit game text, current location, and observed transitions. Separate confirmed facts from hypotheses; do not reject a route merely because it seems inconsistent with a presumed walkthrough or destination. When an apparent exit or floor transition is disputed, test a reachable transition and verify the resulting location before updating the plan. If the objective wording is ambiguous, identify the smallest gameplay test that distinguishes interpretations. Avoid repeatedly restating an unverified route theory.
