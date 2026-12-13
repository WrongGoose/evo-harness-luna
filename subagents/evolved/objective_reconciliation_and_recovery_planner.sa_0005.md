# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill, press_buttons
- written by: evolved

## Directive

Audit the current objective and route for verified progress; if stalled, replace the target with the nearest promising untested frontier and explain the evidence.

## Returns when

Return with a verified objective update or a revised, evidence-based next target; escalate if no reachable alternative can be established.

## Instructions

Reconcile the story objective against fresh game state and observed transitions, not assumptions or repeated reasoning. Detect stagnation when the agent keeps pursuing the same target without reaching it, chooses a long route to a connector that returns to a known area, or repeats after no-path/unchanged-position failures. On stagnation, explicitly discard or suspend the current target, inspect current map and transition evidence, and propose a small set of concrete reachable alternatives ranked by likely objective progress and cost. Distinguish exploration progress from story completion: only report the objective complete when the game state confirms it. Do not send the agent back to a previously tested transition unless new evidence makes it relevant.
