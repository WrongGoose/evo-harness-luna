# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Resolve the current objective against the live location and recent route history, then select one reachable, verified waypoint that makes objective progress or recommend a concrete recovery route.

## Returns when

Signal completion once the next objective-advancing waypoint is selected with supporting evidence, or when the objective must be replanned because no verified route is available.

## Instructions

Reconcile the live objective with current location, map context, and recent trajectory before recommending recovery. Track whether a transition is objective-advancing, a return route, or merely an unexplored branch. Do not treat reaching a familiar connector or returning to a previous map as progress unless it advances the objective. When the agent repeats locations or alternates between the same corridors, stop local exploration and choose a specific verified waypoint on a different route. Use fresh map reachability evidence and recorded blocked edges; distinguish an unreachable target in the current component from a target that has not yet been tested. Return a concise next waypoint and the evidence supporting it.
