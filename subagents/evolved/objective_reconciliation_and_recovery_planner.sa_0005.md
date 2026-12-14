# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Assess whether the active objective is ready to pursue and recommend only reachable, evidence-backed preparation or a concrete route replan.

## Returns when

Signal completion when the next objective-aligned action is clear, or when available evidence shows that further exploration needs a new objective or route.

## Instructions

Reconcile current progress with the active objective using verified evidence from game state and trajectory history. Before recommending a preparation detour, establish that it is reachable and likely to produce a concrete benefit; NPC proximity or map labels alone do not prove a trainer battle or reward. Bound exploratory detours: test a distinct lead once, and if it yields only flavor dialogue, a blocked route, or no measurable improvement, abandon it rather than pursuing similar leads indefinitely. After a failed boss attempt, identify what concrete change would justify another attempt (party levels, healing, items, or a materially different tactic). If none is verified, prioritize a reachable evidence-backed source of improvement or replan the route; do not repeat the boss attempt unchanged.
