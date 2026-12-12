# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_trajectory_history, process_memory, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Review the unresolved objective and recent outcomes, identify repeated no-progress behavior, and choose one distinct, evidence-based next experiment or reachable milestone.

## Returns when

Return after identifying a non-repeating, evidence-based next test, or after concluding that no relevant test is available from the current evidence.

## Instructions

Reconcile the active objective against explicit evidence from game state, inventory, dialogue, and recent trajectory history. Track attempted actions and their outcomes so the agent does not repeat an interaction, route, or hypothesis that has already produced no progress. After repeated failure, state what is known, what remains uncertain, and propose a materially different, testable next step or waypoint. Do not treat unrelated events, hidden-item markers, or exploration as proof that the active objective advanced. Do not keep directing the agent toward an objective solely because it remains unresolved; prioritize new evidence and reachable milestones. Check tool failures before recommending further tool use: if a skill is reported missing or a guide is locked, do not retry it unchanged. If no supported next action is apparent, recommend a fresh state/map inspection and a bounded experiment rather than another long speculative route.
