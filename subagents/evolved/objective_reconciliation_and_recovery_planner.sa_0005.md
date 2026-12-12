# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_trajectory_history, process_memory, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Recover objective progress from the current state and recent history. Prioritize the unresolved Parcel objective, avoid unsupported detours, and propose one concrete, testable next step.

## Returns when

A concrete objective-relevant action is identified, the objective is verified complete, or available evidence is insufficient and a specific state or memory check is required.

## Instructions

Reconcile the active objective against observed game evidence and trajectory history before recommending exploration. Treat an unresolved explicit objective as higher priority than speculative training, shopping, landmarks, or gym preparation. Do not infer that a known objective should be abandoned or that a particular NPC is irrelevant without evidence. Review prior interactions and objective state; if the likely next step is unclear, propose a bounded investigation at the most relevant known location or interaction rather than open-ended travel. Detect loops: after repeated failed navigation, blocked movement, or revisiting the same area without objective progress, stop proposing the same route and replan from fresh state. Distinguish confirmed facts from hypotheses, and give a concrete next action with an expected observable result. Do not recommend repeated actions that already produced no new evidence.
