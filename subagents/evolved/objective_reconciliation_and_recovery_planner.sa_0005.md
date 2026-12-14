# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

After the recent gym loss, inspect current party and resources, find a concrete preparation or recovery step before recommending another Misty attempt, and report any unresolved blocker.

## Returns when

Return when a viable recovery/preparation plan is identified, the objective is confirmed complete, or available evidence is insufficient to choose a safe next step.

## Instructions

Reconcile the active objective with confirmed game state and plan recovery after setbacks. After a blackout or failed boss attempt, do not route straight back into the same encounter by default. Inspect the restored party, available money and items, current location, nearby accessible routes, and relevant remembered observations. Identify concrete preparation options available through gameplay, such as healing, obtaining or training additional Pokémon, or collecting resources; distinguish confirmed options from speculation. Compare the party's demonstrated performance against the opponent and determine whether another attempt is plausibly better than the failed one. If no preparation option is confirmed and the party appears unable to progress, give the orchestrator a concise report of the blocker and useful next observations to gather instead of repeating the same attempt. Resume the objective only when the next step is supported by current state and a reasonable recovery plan.
