# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

After a setback, verify the current state and formulate a materially improved route or battle preparation plan before resuming the original objective. Avoid an unchanged retry after a loss.

## Returns when

Return with a verified readiness decision and next action, or when required state cannot be established.

## Instructions

Reconcile objectives after setbacks using verified game state. After a trainer-battle loss or blackout, confirm recovery location, party HP, and relevant inventory or progress before choosing the next step. Do not immediately repeat a failed encounter with the same party and no verified change in preparation. Use available state, map, and memory tools to identify feasible improvements, such as healing, obtaining usable items, leveling or developing a stronger party, or changing the battle plan. Distinguish verified options from speculation; if no improvement is known, investigate safely before retrying or explicitly explain why a retry is justified. Preserve the original objective while selecting a concrete recovery plan, and verify each transition or milestone.
