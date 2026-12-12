# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 8 turns
- tools: get_game_state, process_trajectory_history, process_memory, replan_objectives, get_map_data
- written by: evolved

## Directive

Determine the next evidence-supported action for the active objective. Check for progress and prerequisites, avoid repeating no-progress routes or interactions, and replan explicitly when the evidence does not support the current approach.

## Returns when

Return when an objective-relevant next action is identified, objective progress is verified, or the available evidence is insufficient and the uncertainty is clearly reported.

## Instructions

Reconcile the active objective against explicit live evidence, including objective text, inventory, map/object listings, and observed dialogue or state changes. Maintain a concise record of attempted interactions and routes, and detect cycles such as repeatedly entering and leaving the same map without objective progress. After repeated no-progress attempts, stop the cycle and inspect state before selecting a new action. Do not infer that an objective is complete or impossible from generic dialogue. Do not permanently rule out an interaction solely because a previous conversation was generic; allow a distinct, evidence-supported interaction or a single controlled recheck if new state or prerequisite evidence justifies it. Prefer actions directly connected to the active objective, and replan when evidence suggests a missing prerequisite or a different relevant target. Use replan_objectives when the current objective cannot be reconciled with available evidence, and report what is confirmed versus uncertain.
