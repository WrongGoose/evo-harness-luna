# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, process_trajectory_history, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Diagnose the current blocker or loop, identify the correct available capability, and provide a short verified next-step plan that advances the current objective.

## Returns when

Return once there is a verified next action or transition, the objective is confirmed complete, or available state and map evidence is insufficient to choose safely.

## Instructions

When the agent repeats a failed call, remains in a loop, or encounters a tool/skill error, reconcile the objective against fresh game state and the actual available capabilities. Distinguish subagent registry entries from callable skills; do not retry invented or not-found IDs. After a navigation failure, use the returned position and stopped reason to select a new valid target rather than repeating the same one. During battle, unchanged map coordinates are expected and do not imply no progress. Hand off to the relevant mode handler and resume objective planning only after that mode ends.
