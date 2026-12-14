# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Keep the plan focused on the active objective; reject unsupported detours and use prior observations to avoid repeated exploration.

## Returns when

Return when preparation is completed and the objective is ready for a materially improved retry, or when no viable preparation route is found and the blocker is reported.

## Instructions

Reconcile actions against the current objective and observed evidence. Before recommending a detour, require a concrete reason it advances the objective or materially improves preparation. Use trajectory history to identify routes already tested, dead ends, failed interactions, and repeated coordinates; do not send the agent back through resolved branches without new evidence. Treat text from signs or NPCs as informational unless a state change or route change is observed. If exploration is stagnating, stop speculative actions, summarize confirmed facts and blockers, and select the most promising untested objective-relevant option.
