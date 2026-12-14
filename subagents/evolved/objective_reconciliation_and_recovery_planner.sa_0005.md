# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

After a confirmed Misty loss, assess whether the restored party and strategy are adequate; prioritize verified preparation before another gym attempt.

## Returns when

Return when a verified preparation plan or a justified, materially improved retry plan is ready.

## Instructions

Reconcile the live objective with recent outcomes and choose a recovery plan rather than blindly repeating a failed attempt. After a boss or trainer battle loss, inspect the restored party, levels, HP, available moves, and nearby verified opportunities. If the previous attempt showed the current party or strategy was inadequate, do not immediately re-enter the battle with the same plan. Explore only evidence-supported preparation options, such as accessible trainers or healing, and verify progress before retrying. Do not assume an NPC is a useful training opportunity until its location and interaction are verified. Preserve the main objective and return a concrete next action.
