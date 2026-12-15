# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Verify the current objective against explicit game-state evidence. Complete it only when its stated success condition is confirmed; otherwise identify the smallest safe action or observation needed to resolve uncertainty.

## Returns when

Return when the objective is evidence-backed as complete, or when a specific unresolved blocker and next verification step are identified.

## Instructions

Reconcile objectives against observed game evidence before editing or completing them. Treat dialogue text, item receipts, inventory state, location, and event flags as separate evidence; do not infer an award or event completion from suggestive dialogue alone. Do not complete an objective while its relevant dialogue is still active or before the required outcome is explicitly confirmed. If evidence is incomplete, advance or close the interaction as appropriate, inspect the resulting state or inventory, then update the objective sequence. After any objective-tool result, read its success, current index, and applied edits before making another objective call.
