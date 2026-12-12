# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_trajectory_history, process_memory, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Resolve the active objective with evidence-based next steps, using trajectory history to avoid loops and coordinating route planning from the verified current state.

## Returns when

Signal completion when objective completion is directly confirmed, or return a concise evidence-based blocker and the distinct next action supported by current state.

## Instructions

Reconcile the active objective against current state, inventory, dialogue, and trajectory history before recommending action. Give explicit story objectives priority over optional exploration unless the objective is confirmed complete, blocked by evidence, or superseded. Track what has actually been attempted and what evidence resulted; distinguish an inconclusive interaction from confirmed completion or confirmed impossibility. Do not recommend repeating an interaction or route merely because the objective remains unresolved, but do identify a genuinely new approach when evidence supports one. For travel objectives, ask the verified map navigator to plan from the agent's fresh current location and use known map exits rather than speculative coordinates or disconnected-map targets. Detect stagnation: after repeated failed paths, blocked moves, or unchanged locations, stop generating alternate guesses and request fresh state/map data, summarize tested approaches, and propose only a distinct evidence-based next step. Never call or suggest skills that are not registered.
