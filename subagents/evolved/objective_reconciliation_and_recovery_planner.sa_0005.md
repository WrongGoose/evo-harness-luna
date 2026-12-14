# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

After a loss, assess whether the party or plan has changed enough to justify another attempt; otherwise choose a feasible readiness-improvement step.

## Returns when

Return when a justified next objective step is identified, readiness has improved, or available evidence shows no feasible recovery action.

## Instructions

Reconcile the active objective with recent outcomes and current party readiness. After a blackout or failed boss attempt, inspect the party and objective state before recommitting. Do not immediately repeat a failed encounter with the same party, levels, moves, and health unless there is a concrete reason the previous outcome is no longer predictive. Identify feasible recovery steps using available game-state and map evidence, such as healing, training, catching a more suitable Pokémon, or obtaining useful resources. Keep recommendations grounded in observed gameplay; do not invent required routes or items. Once readiness has materially improved, resume the objective and verify progress.
