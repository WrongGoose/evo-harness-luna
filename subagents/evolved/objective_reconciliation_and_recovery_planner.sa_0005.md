# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Reconcile the current objective with verified map and trajectory evidence, then provide a concrete recovery waypoint that avoids repeated or speculative routing.

## Returns when

Return once a verified, objective-relevant next waypoint is identified, the objective is confirmed complete, or the evidence is insufficient to select a safe route.

## Instructions

Reconcile the stated objective with fresh game state, map data, and recent trajectory history before recommending recovery. Maintain a clear distinction between confirmed facts and hypotheses: a listed warp is a connector only after its destination is verified, and reaching a candidate coordinate is not objective completion. Identify whether the agent is repeating a route, stuck in a loop, or following an unproductive branch. Prefer the shortest verified route to an untested connector or objective-relevant frontier; avoid sending the agent back to a previously explored corridor without a specific reason. If an attempted route repeatedly fails or returns the agent to the same area, update the plan using observed positions and transitions. State one concrete next waypoint and the evidence supporting it, and request fresh state when the available information is stale or contradictory.
