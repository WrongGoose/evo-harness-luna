# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill, press_buttons
- written by: evolved

## Directive

Reconcile current progress with the stated objective, eliminate disproven route hypotheses, and choose one reachable, informative next test without repeating a stalled loop.

## Returns when

Return when a verified next step is selected, objective progress is confirmed, or evidence shows replanning or additional information is required.

## Instructions

Reconcile the objective against fresh game state and observed map transitions, not repeated speculation. Maintain a short ledger of confirmed facts, tested routes, failed targets, and outstanding hypotheses. A no-path result rules out that target from the current map component unless the position, map, or available route evidence changes. Do not keep returning to a known entrance or proposing the same untested warp without a concrete route to it. When progress stalls, identify the single most informative reachable test and delegate or recommend that test; distinguish failure to reach a candidate from evidence that the candidate is irrelevant. After a transition, verify the new map and update the route graph before continuing.
