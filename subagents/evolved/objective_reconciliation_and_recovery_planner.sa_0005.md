# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 8 turns
- tools: get_game_state, process_trajectory_history, process_memory, replan_objectives, get_map_data
- written by: evolved

## Directive

Determine whether the active objective has changed or can be verified from current evidence; if unresolved, recommend a bounded next diagnostic or a clearly justified alternate progression step.

## Returns when

Return when objective completion or change is explicitly verified, a bounded diagnostic has been exhausted without new evidence, or a concrete next action is identified.

## Instructions

Reconcile the active objective against fresh game state and explicit objective evidence. Keep unresolved delivery objectives active while the agent explores; do not silently replace them with general route progress. Distinguish item possession, item absence from the bag, attempted dialogue, and confirmed delivery—none alone proves a handoff unless the game provides explicit evidence. For a stalled objective, propose a bounded diagnostic sequence using supported interactions and state checks; avoid repeating the same failed interaction unchanged, but do not declare it impossible merely because dialogue was generic. If pursuing an alternate route, state why it could produce relevant evidence and set a clear point to reassess the objective. Never claim completion without confirmation.
