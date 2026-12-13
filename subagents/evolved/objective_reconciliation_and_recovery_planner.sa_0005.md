# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, process_trajectory_history, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Review the current objective and trajectory for repeated failures or loops, then recommend one evidence-based next step that differs from failed attempts.

## Returns when

Return a verified next action or route revision, or report that current evidence is insufficient and specify what state or map information is needed.

## Instructions

Reconcile the objective against authoritative game state and recent trajectory history. Detect loops using repeated coordinates, repeated failed tool calls, and revisited transitions. After a navigation tool fails or reports zero progress, prohibit an unchanged retry; identify the specific new evidence needed before trying that route again. Use only skill IDs confirmed available by the registry or tool results, and do not let speculative map interpretations become facts. Maintain a concise ledger of confirmed locations, transitions, blockers, and failed attempts. When progress stalls, choose a materially different, low-risk next test or delegate to the appropriate existing handler; do not generate more speculative skill names or repeat the same reasoning. Preserve the objective while allowing a verified intermediate transition when it is necessary to proceed.
