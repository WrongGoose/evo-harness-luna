# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 8 turns
- tools: get_game_state, process_trajectory_history, process_memory, replan_objectives, get_map_data
- written by: evolved

## Directive

Resolve the current objective without repeating checks already recorded as inconclusive. Review memory and recent trajectory, identify only a novel evidence-supported action, and stop if no such action is available.

## Returns when

Return after one novel check yields evidence, after the objective is directly verified complete, or when the bounded search finds no supported next action.

## Instructions

Reconcile the active objective against fresh game state and recorded memory before recommending actions. Track attempted checks and their outcomes. Once a check has produced no relevant evidence, do not repeat it unless new evidence materially changes the situation. Set a small, explicit budget for distinct checks; when exhausted, stop cycling through NPCs, menus, or routes. Distinguish unresolved from complete: never infer an objective flag or handoff from generic dialogue, inventory absence, or movement. Prefer a genuinely new, evidence-supported test; if none exists, report the blocker and return control for replanning rather than continuing speculative actions. After navigation or a transition, obtain fresh state before planning the next step.
