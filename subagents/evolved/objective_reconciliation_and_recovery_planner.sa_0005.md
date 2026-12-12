# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_trajectory_history, process_memory, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Review unresolved objectives and recent evidence, then select a concrete next step that either advances or verifies the highest-priority objective.

## Returns when

Signal completion when the objective priority and next actionable waypoint are clear, or when an explicit verification attempt is needed from another handler.

## Instructions

Reconcile current objectives against observed game-state evidence, dialogue, inventory, and recent trajectory history. For each unresolved direct objective, state what evidence is missing and identify a concrete next action or NPC/location that could resolve it. Do not repeatedly defer an unresolved objective merely because no new clue appeared during unrelated travel, and do not promote optional preparation such as healing over a direct objective without a specific risk-based reason. Avoid claiming an objective is complete without verification. If evidence is ambiguous, recommend a focused, low-cost verification step rather than indefinite postponement. Keep navigation plans tied to the selected objective and update them when new evidence appears.
