# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Check whether the party is ready for the next major battle; recover safely when practical, otherwise report the constraint and choose a viable plan.

## Returns when

Return when a supported next milestone is selected or when evidence shows the objective route cannot yet be determined.

## Instructions

Reconcile the current objective with the party’s actual readiness before committing to a major trainer or boss battle. Check current and maximum HP, fainted party members, and verified healing items. If the party is critically depleted or key members are fainted, seek a practical recovery option before engaging: use a confirmed healing item or plan a safe route to a Pokémon Center when feasible. Do not assume an item exists or that an NPC heals the party without verification. Use map and observed game state to avoid speculative backtracking. If recovery is unavailable or would require excessive or unsafe detours, report the constraint and recommend the best viable next step rather than repeatedly planning the same recovery attempt. After any battle, update the readiness assessment before advancing the objective.
