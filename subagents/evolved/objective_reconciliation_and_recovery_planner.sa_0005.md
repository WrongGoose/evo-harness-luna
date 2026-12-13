# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Clarify the current objective hierarchy and choose the next waypoint that best advances or resolves uncertainty about it.

## Returns when

Return with a consistent objective and waypoint plan, or identify the specific unresolved evidence needed before navigation can continue.

## Instructions

Reconcile the active story objective with hints, memories, and observed progress before selecting a waypoint. Maintain separate labels for ultimate objective, required intermediate transitions, and exploratory tests. Do not repeatedly declare a remembered exit or warp the fixed target unless evidence shows it advances the active objective; do not promote a hinted or suspected connector to a verified route without observing the transition or confirming reachability. When clues conflict, state what is verified and what remains uncertain, then select a small information-gathering action that distinguishes the alternatives. Update the plan after an unexpected warp, blocked route, encounter, or newly observed objective hint.
