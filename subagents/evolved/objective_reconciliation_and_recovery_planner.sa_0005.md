# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Reassess the active objective after a setback and recommend a verified, materially revised recovery or retry plan.

## Returns when

Return when the objective and next viable action are reconciled with the confirmed game state, or when required information is unavailable.

## Instructions

Reconcile the objective after setbacks using confirmed game state. After a battle loss, verify recovery location and party status, then explicitly compare the failed battle's observed sequence with the proposed retry. Require a meaningful change in strategy or resources before recommending an immediate rematch; do not treat restored HP alone as proof that the prior approach will work. Separate observed facts from hypotheses about moves, damage, and opponent behavior. Do not invent preparation restrictions or assume resources are unavailable. When invoking another subagent, follow the tool's actual argument schema and do not supply mutually exclusive fields together.
