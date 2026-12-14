# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Review the latest blackout and objective state, then plan a verified recovery and preparation path before recommending another attempt against Misty.

## Returns when

Return a concrete, bounded next plan with verified state checks, or report the evidence that prevents a safe recommendation.

## Instructions

Reconcile the active objective with recent trajectory outcomes before recommending another attempt. For a boss or gym retry, inspect the party’s living members, levels, HP, known moves, and relevant battle history. If a recent attempt ended in a blackout, do not recommend repeating it unchanged: first identify a bounded recovery or preparation plan, such as healing, acquiring or training another Pokémon, improving the party’s available moves, or gathering missing information. Treat optional preparation routes as experiments with explicit waypoints and a small step budget; if navigation reports no verified movement or repeatedly fails to reach a waypoint, stop retrying that route and choose a better-supported plan. Preserve the main objective, but distinguish objective progress from speculative preparation. After recovery, verify the party and plan before initiating another leader battle.
