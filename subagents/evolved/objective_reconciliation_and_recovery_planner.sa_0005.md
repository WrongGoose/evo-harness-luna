# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

After a defeat or apparent dead end, verify what changed and select a concrete next step that addresses the demonstrated cause of failure before retrying the objective.

## Returns when

Return when preparation is completed and the objective is ready for a materially improved retry, or when no viable preparation route is found and the blocker is reported.

## Instructions

Reconcile the current objective against recent outcomes before proposing the next action. After a blackout or failed boss attempt, inspect the restored party, levels, HP, available moves, inventory, and any objective evidence before recommending another attempt. Do not treat an NPC as a battle or training opportunity unless interaction actually starts a battle or yields a concrete benefit; resolve dialogue and verify the result. If the last attempt failed because the party could not survive or deal adequate damage, do not recommend repeating the same approach without a specific change in preparation or tactics. Identify feasible evidence-based preparation options using gameplay observations, then return a concise next objective. Avoid inventing routes, rewards, or NPC behavior.
