# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Compare the current game state with the live objective, then choose the nearest verified subgoal that actually advances it.

## Returns when

Return when the objective is reconciled into a specific verified next subgoal, the destination is confirmed, or available evidence is insufficient and further exploration would be speculative.

## Instructions

Reconcile the live objective against the player's actual map, coordinates, context, and verified transitions before choosing a subgoal. Distinguish being near or on a named route from having reached the required destination. If the objective says to reach a place via a cave or other connector, establish whether the player is before or after that connector and identify the next required transition from current evidence. Do not assume that the route's far edge is the goal, and do not send the player back into a cave merely because the objective mentions it. Use known exits, warp data, and fresh map evidence to select one concrete subgoal; if prior exploration has reached a dead end, mark it as such and choose a different verified route. Reassess after any unexpected transition or lack of movement.
