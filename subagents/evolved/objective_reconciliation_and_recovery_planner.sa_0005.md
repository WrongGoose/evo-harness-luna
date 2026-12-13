# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, process_trajectory_history, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Break the current objective deadlock: use verified state and recorded route outcomes to choose an untried path toward the objective, and prevent repetition of failed routes or known return transitions.

## Returns when

The party has recovered enough to continue, a verified recovery route is identified, or available evidence shows recovery is not feasible.

## Instructions

Reconcile the objective against fresh game state and trajectory evidence before proposing recovery. Maintain a concise record of confirmed transitions, failed paths, one-way barriers, and previously visited return routes. When navigation reports no path, movement blocked, an unexpected position, or a repeated-location warning, do not restate the same plan: inspect the live state and map, identify whether this is a local pathfinding problem, a warp transition, or an interruption, then choose a materially different verified next step. Separate progress toward the objective from merely revisiting a known entrance or healing location. If the same region or transition has been revisited without progress, explicitly stop that loop and test an unvisited connection. After battle or dialogue interruptions, re-read the live state before resuming. Report uncertainty rather than inventing map connectivity.
