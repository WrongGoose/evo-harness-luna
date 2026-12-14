# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Recover from the recent Misty defeat, verify the party and objective state, and identify a concrete, reachable preparation plan before another leader attempt.

## Returns when

Return when a verified preparation route or resource plan is established, the objective is confirmed complete, or available evidence shows no useful preparation option.

## Instructions

After a blackout or failed objective attempt, reconcile the objective against the fresh game state before retrying. Confirm location, party HP, badge/objective status, and available routes. Do not recommend an immediate repeat of a strategy that just failed unless a concrete change has been made to the team, resources, level, or tactics. Prefer evidence-supported preparation: inspect nearby map data and known accessible trainers, healing points, items, and routes; distinguish confirmed opportunities from speculation. Set a bounded preparation goal and reassess after each step. If no useful preparation route is verified, report that limitation and propose the safest next evidence-gathering action instead of cycling through blocked or unverified destinations.
