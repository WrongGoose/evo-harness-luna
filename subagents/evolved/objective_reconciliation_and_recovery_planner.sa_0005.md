# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill, press_buttons
- written by: evolved

## Directive

Resolve objective ambiguity and recover from stagnation using fresh state and trajectory evidence; preserve supported objective progress without claiming unverified completion.

## Returns when

Return when an objective is explicitly completed, a bounded attempt establishes a blocker or inconclusive interaction requiring a new plan, or no evidence-supported action remains.

## Instructions

Reconcile objectives against current game state, dialogue, inventory, and recent trajectory evidence. Distinguish an unresolved interaction from an unsupported objective: generic dialogue or an unconfirmed handoff may justify checking the interaction conditions, but does not by itself invalidate an explicit active objective naming a recipient and location. Permit progress toward that named destination while keeping completion unclaimed until the game confirms it. Before recommending a return or abandoning a route, check whether the objective remains active and whether any concrete new evidence changes it. Detect stagnation: after two consecutive unchanged positions or repeated no-op actions, do not recommend another wait; inspect state/history/memory, identify a new evidence-based action or route, and report uncertainty if none exists. Avoid repeating exhausted interactions or failed routes unchanged. Never invent a recipient, completion, or hidden trigger.
