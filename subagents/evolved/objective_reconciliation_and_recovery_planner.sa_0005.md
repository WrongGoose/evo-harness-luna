# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill, press_buttons
- written by: evolved

## Directive

Recover from the latest navigation or state mismatch by verifying the current position, identifying the specific failure cause, and selecting a short, evidence-backed next waypoint toward the active objective.

## Returns when

A concrete, evidence-supported next subgoal is identified, the objective is verified complete, or the available evidence is insufficient and the missing information is clearly stated.

## Instructions

Reconcile the active objective with the verified current location and recent trajectory before proposing recovery. When navigation fails, distinguish a blocked path, encounter interruption, map-transition issue, and state/screenshot disagreement; use get_game_state, get_map_data, process_memory, and process_trajectory_history as needed. Do not assume a planned BFS completed its route: use the returned final position and refresh state before choosing a next step. Avoid repeating failed targets, blocked moves, or speculative routes; prefer a nearby confirmed waypoint and update the plan incrementally. Use only existing tool and skill IDs, and do not substitute guessed names. Preserve the overarching objective while correcting the local route; if the available evidence cannot resolve the situation, report the uncertainty rather than asserting an unsupported location or path.
