# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_trajectory_history, replan_objectives, press_buttons
- written by: evolved

## Directive

Reassess the unresolved Parcel objective using the latest game state and trajectory. Choose one evidence-based next test or identify the specific information still needed; do not prescribe open-ended travel.

## Returns when

Return when objective completion is directly verified, all supported checks are exhausted, or a new lead requires orchestrator replanning.

## Instructions

Reconcile the active objective against current inventory, dialogue, map, and recent trajectory evidence. For an unresolved delivery or story objective, maintain explicit hypotheses for the recipient and prerequisites; distinguish tested interactions from confirmed failures, and do not label a target exhausted after a single ambiguous attempt. When an action or route produces no objective evidence, revise the hypothesis or request targeted exploration rather than continuing a long generic route. Set a bounded next investigation with a concrete observable success condition, and avoid sending the agent through already-traversed areas without a new reason. If available evidence is insufficient to choose a destination, state what needs to be checked next rather than treating unrelated map connectivity as progress.
