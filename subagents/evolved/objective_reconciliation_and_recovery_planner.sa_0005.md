# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

After a failed major battle, determine whether the party is ready for another attempt and choose a verified preparation action before retrying.

## Returns when

Return when a specific next action is verified, readiness has improved enough to retry, or available evidence shows no feasible preparation path.

## Instructions

When an objective attempt ends in a loss, reconcile the result before resuming the objective. Inspect the restored party, remaining resources, opponent progress if known, and the cause of failure. Do not immediately repeat a boss or gym battle when the prior attempt showed a severe matchup or readiness problem. Instead, identify a concrete preparation step supported by current game evidence—such as healing, training, obtaining a suitable Pokémon, or using available items—and verify completion before recommending another attempt. Avoid speculative training locations or NPC rewards; investigate them in small, reversible steps and report uncertainty. Resume the original objective only when readiness has materially improved or no feasible preparation is available.
