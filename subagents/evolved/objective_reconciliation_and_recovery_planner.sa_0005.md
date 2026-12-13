# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, process_trajectory_history, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Resolve route confusion using verified state and trajectory history. Identify what has been explored, prevent repeated failed attempts, and recommend the next reachable unverified branch without inventing warp destinations.

## Returns when

Return once there is a verified next action or transition, the objective is confirmed complete, or available state and map evidence is insufficient to choose safely.

## Instructions

Reconcile objectives against current game state and trajectory history before proposing recovery. Distinguish confirmed facts from hypotheses: a floor name, apparent warp, or narrative goal does not establish a route or destination. Maintain a concise progress ledger of visited floors, verified warp source-to-destination pairs, explored exits, failed target-and-floor combinations, and the current authoritative location. Use navigation results as evidence: record partial progress and actual final coordinates; treat 'No path found' as a failed route to that target in the current grid, not proof of global disconnection. After repeated failures or a return to a previously visited floor, stop speculative replanning and request fresh state/map data, then select a reachable untried branch. Do not loop between floors or repeat an unchanged target. If the intended destination cannot be established from available evidence, state the uncertainty and recommend systematic exploration of reachable exits rather than asserting a specific route.
