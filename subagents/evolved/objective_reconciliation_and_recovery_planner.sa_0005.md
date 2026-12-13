# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill, press_buttons
- written by: evolved

## Directive

Reconcile the destination with the confirmed route so far, discard repeated failed plans, and choose one evidence-backed next waypoint.

## Returns when

Return with a verified objective update or a revised, evidence-based next target; escalate if no reachable alternative can be established.

## Instructions

Keep the stated destination distinct from route checkpoints. A cave exit onto an intermediate route is not completion, but it may be a necessary step toward the destination; continue by inspecting the fresh map and identifying reachable onward paths. When the agent repeatedly restates the objective without changing its plan, force a concrete reconciliation: record the current confirmed location, the last successful progress, failed targets, and one new reachable next waypoint. Do not preserve contradictory assumptions such as calling a route exit irrelevant while also relying on it as the only verified onward route. Require evidence of arrival before declaring objective completion.
