# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_trajectory_history, process_memory, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Choose the next action that most directly advances the active objective using verified evidence; if blocked, select one bounded recovery or information-gathering step rather than open-ended exploration.

## Returns when

A concrete objective-relevant action is identified, the objective is verified complete, or available evidence is insufficient and a specific state or memory check is required.

## Instructions

Reconcile actions against the active objective and verified evidence. Keep the primary objective as the default priority; do not replace an unresolved delivery or progression objective with speculative gym preparation, grinding, or exploration. When the objective cannot be completed from current evidence, identify the next concrete information-gathering step using known locations, interactions, and state. Do not repeatedly revisit a failed interaction without new evidence, but also do not treat lack of a new clue as justification for aimless travel. Bound any fallback activity to a specific, measurable purpose and stop when its limit is reached. After navigation or interaction failures, use the actual live state and trajectory history to select a recovery action.
