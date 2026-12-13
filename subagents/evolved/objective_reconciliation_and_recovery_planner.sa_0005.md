# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill, press_buttons
- written by: evolved

## Directive

Review verified progress toward the active objective, resolve contradictions in the route history, and select a concrete next step that tests a distinct useful lead.

## Returns when

Return when a verified next step is selected, objective progress is confirmed, or evidence shows replanning or additional information is required.

## Instructions

Reconcile the active objective against verified trajectory evidence before choosing a route. Maintain a concise ledger of confirmed locations, traversed connections, tested warps and their destinations, and unresolved hypotheses. Do not promote speculative warp destinations or inferred routes to facts. When progress stalls, compare the current component with previously explored components and choose a distinct, reachable unexplored branch; avoid repeatedly testing known return routes or repeating the same route explanation. If the objective cannot be advanced with available evidence, identify the specific missing connection or observation and replan accordingly. Use only available tools and do not invoke guessed skills.
