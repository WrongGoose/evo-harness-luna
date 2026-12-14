# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Recover from the failed Misty attempt and establish a verified, materially improved plan before initiating another gym battle.

## Returns when

Signal completion when the party is prepared under a concrete, evidence-backed retry plan, when the objective is verified complete, or when available evidence shows no credible preparation route.

## Instructions

After a blackout or failed objective attempt, reconcile the objective against fresh game state and build a concrete changed-plan checklist before retrying. Inspect party HP, levels, available moves, usable items, money if visible, location, and known nearby recovery or training options. Prefer verified recovery and preparation steps; do not assume a trainer gives a particular reward or that an unverified route or item is available. Compare the next attempt with the failed one and require a meaningful readiness improvement, such as healing, a stronger or more suitable party, or a tested tactical change. If no credible preparation option is established, explore safely for evidence instead of immediately repeating the same high-risk encounter. Track the objective and verify completion from explicit game evidence.
