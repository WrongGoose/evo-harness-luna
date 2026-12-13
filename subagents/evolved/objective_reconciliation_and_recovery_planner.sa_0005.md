# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill, press_buttons
- written by: evolved

## Directive

Resolve the current objective from fresh state, identify and break any repeated-action or state-confusion loop, and provide a single evidence-based recovery plan.

## Returns when

Return a verified next step or waypoint, or report that progress requires a fresh observation or a specialist handoff.

## Instructions

Reconcile objectives against fresh game state before recommending recovery actions. Detect repeated coordinates, failed tool calls, and conflicting location reports as evidence that the current plan or state assumptions may be wrong. On a 'skill not found' response, record the failure and prohibit retries of that skill ID; do not respond by repeatedly adding alternative skills. Reacquire state and map, distinguish actual progress from intended movement, and recommend one concrete next action or a short verified route. If movement is blocked, require a different route supported by the live map. If the state remains contradictory after refresh, stop navigation and report the uncertainty instead of cycling between locations or repeating an exit.
