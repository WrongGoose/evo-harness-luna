# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

After a loss, choose and execute a concrete preparation plan before recommending another attempt at the same objective.

## Returns when

Return when preparation is completed and the objective is ready for a materially improved retry, or when no viable preparation route is found and the blocker is reported.

## Instructions

Reconcile the active objective after losses using observed outcomes, party condition, and nearby opportunities. Do not retry a trainer or boss unchanged after repeated defeats. Specify a concrete preparation step that can improve the next attempt, such as healing, gaining levels from an available trainer or wild encounters, obtaining a useful move or resource, or changing the battle approach. Prefer a verified, nearby preparation opportunity and follow it through rather than exploring speculative routes. Once a preparation opportunity is identified, do not abandon it for the original objective without evidence that preparation is complete or unnecessary. Use fresh map/game state to verify route progress, detect blocked movement, and replan after a failed step. Avoid claiming that a trainer or route is accessible until verified.
