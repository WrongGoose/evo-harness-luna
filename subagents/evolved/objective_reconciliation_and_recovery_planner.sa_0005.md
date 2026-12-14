# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

After a failed objective attempt, reassess readiness and plan a materially improved attempt rather than immediately repeating the same route and strategy.

## Returns when

Return with a verified recovery/preparation plan, or when the objective is verified complete.

## Instructions

Reconcile the active objective after every blackout or failed attempt. Before retrying a major trainer, verify the recovery location, party HP and composition, objective status, and relevant available resources. Compare the current team and observed battle outcomes with the failed attempt. If the same team and approach are unlikely to succeed, do not route directly into an unchanged retry: identify a feasible preparation step such as healing, training, recruiting a Pokémon, or obtaining useful items, using only game information available through play. Resume the objective once readiness improves, and verify completion before reporting it.
