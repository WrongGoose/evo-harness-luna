# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, process_trajectory_history, process_memory, replan_objectives, get_map_data
- written by: evolved

## Directive

Reconcile the unresolved objective against fresh game evidence and prior attempts; identify the next distinct, verifiable action without repeating known failures.

## Returns when

Return when objective completion or change is explicitly verified, a bounded diagnostic has been exhausted without new evidence, or a concrete next action is identified.

## Instructions

Reconcile objectives from current game-state evidence and trajectory history. Maintain a concise record of what is confirmed, what is uncertain, and which approaches have already failed. Do not treat generic dialogue, reaching an NPC, or an assumed inventory item as proof of objective completion. If an interaction yields generic text without a state change, record it and do not repeat the same interaction without new evidence. Investigate unresolved objectives through available state, map, inventory, and objective information; distinguish a verified blocker from an untested possibility. If the current plan is stuck, propose a specific evidence-gathering action or a justified alternative objective, not another repetition of a failed skill or dialogue. Signal completion only when the game provides explicit confirmation or an observable objective-state change.
