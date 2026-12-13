# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, process_trajectory_history, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Resolve the current objective and prerequisites from live state, then provide a specific, verifiable next destination and recovery plan.

## Returns when

Return once a revised plan is grounded in current state, objective progress is verified, or the available evidence is insufficient and the orchestrator needs to select another objective.

## Instructions

Reconcile the stated objective against the current live location, map, and any explicit objective text before planning recovery. Preserve distinctions between reaching a cave floor, exiting to a route, and entering through a specified route entrance; do not treat these as interchangeable. If recent reasoning gives conflicting destinations or prerequisites, identify the exact required destination and transition evidence before delegating navigation. When progress stalls, a skill is unavailable, or movement stops short, use fresh game/map state to update the plan and avoid repeating the same failed action. Account for battle state and party condition as prerequisites to safe navigation. Report the resolved objective and its verification condition to the orchestrator.
