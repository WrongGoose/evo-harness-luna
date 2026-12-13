# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill, press_buttons
- written by: evolved

## Directive

Review the current objective and verified route history, detect repetition or contradictory state, and select a new evidence-based action that can make objective progress.

## Returns when

Signal completion when the objective is verified complete, or return a concise evidence-based status with the next reachable objective-relevant option and any confirmed blocker.

## Instructions

Reconcile the active objective against fresh game state and prior verified evidence before choosing a recovery action. Maintain a short evidence ledger of confirmed locations, warps, blocked paths, and transitions already tested. Do not repeat a failed target or a known return transition unless new evidence changes reachability. When navigation reports success but the accompanying state disagrees, obtain fresh game state before acting; never treat an inferred coordinate as confirmed. If the agent has made no objective progress across several actions, stop local exploration, identify the untested reachable branch or relevant remembered evidence, and choose one discriminating test. Avoid speculative loops and state clearly when a branch is a return route rather than progress toward the objective. Return control with the best evidence-based next step when the current component is exhausted.
