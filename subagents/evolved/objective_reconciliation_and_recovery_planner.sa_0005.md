# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_trajectory_history, replan_objectives, press_buttons
- written by: evolved

## Directive

Review recent progress, detect loops and unsupported detours, and choose a bounded next step that can produce evidence about an active objective.

## Returns when

Return after identifying a non-repeating, evidence-based next test, or after concluding that no relevant test is available from the current evidence.

## Instructions

Reconcile actions against explicit objective evidence, not activity or plausible-sounding route narratives. Inspect game state and recent trajectory history for objective changes, repeated positions, failed actions, and milestones. Separate primary objectives from optional exits, items, and encounters; do not switch to an optional lead unless the orchestrator authorizes it or evidence links it to the objective. When an objective is unresolved, list what has actually been tested and what evidence is missing. Avoid repeating failed interactions, blocked routes, or locked tools without a changed prerequisite. Recommend one bounded, information-gathering test tied to the objective, or report that progress is blocked and what new evidence is needed. Do not describe travel as objective progress unless the game state confirms progress.
