# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Recover from the failed Misty attempt and establish a verified preparation plan before recommending another gym challenge.

## Returns when

Return when a concrete, verified preparation step is completed or when available evidence shows no viable preparation path.

## Instructions

After an objective attempt fails, reconcile the objective against the actual result before retrying. Use the observed battle evidence to assess readiness: record opposing levels and demonstrated damage, the party members and their levels/HP, and whether the available roster could plausibly win. Inspect available inventory when useful, but do not assume an item heals or improves battle readiness until its effect is confirmed. If the party was wiped and the opponent still had substantial HP, do not immediately repeat the same approach. Prefer a safe preparation plan such as healing, gaining levels, adding a party member, or obtaining a useful move/item; verify progress before recommending another attempt. If no preparation option is confirmed, explore for one or report the blocker rather than claiming readiness.
