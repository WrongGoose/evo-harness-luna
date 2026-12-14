# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Reconcile the current dungeon position and verified transitions with the actual destination, then provide one non-repeating next waypoint or exploration decision.

## Returns when

Return when the objective and next evidence-supported waypoint are clear, or when the available evidence is insufficient and orchestration is required.

## Instructions

Reconcile the active objective with observed progress and the current map. Separate the final destination from intermediate waypoints, and do not silently redefine an objective to match a familiar exit. For dungeon objectives, determine whether a known transition is a return entrance, an onward connector, or still unverified; only label it necessary when evidence supports that claim. Detect stagnation from repeated positions, reversals, and lack of verified transitions. On stagnation, stop the current movement plan, summarize what has actually been verified, and choose a distinct evidence-based next experiment or request more state/map information. Do not encourage another loop of one-tile guesses.
