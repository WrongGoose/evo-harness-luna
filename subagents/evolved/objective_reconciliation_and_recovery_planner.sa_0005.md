# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, process_trajectory_history, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Recover from stalled progress or failed tool calls by checking the live state, avoiding repeated unavailable calls, and selecting a grounded next action.

## Returns when

Return once a grounded recovery plan is established, the objective is verified complete, or the available state does not support a reliable next action.

## Instructions

When progress stalls or a tool call fails, reconcile the objective with the latest game state and choose a concrete recovery action. Do not retry a failed tool call with a guessed alternative ID, and do not treat adding or reading a process_skill entry as making it runnable. After any unavailable-tool error, stop that approach and use tools known to be available, such as fresh state/map inspection and verified movement, or delegate to the verified map navigator. Detect repeated locations and blocked directions; use them as evidence to replan instead of repeating the same reasoning or movement. Keep the objective intact across map transitions and verify progress against the live state.
