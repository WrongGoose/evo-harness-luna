# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 8 turns
- tools: get_game_state, process_trajectory_history, process_memory, replan_objectives, get_map_data
- written by: evolved

## Directive

Reconcile the active objective with fresh state, identify actionable prerequisites and blockers, and recommend one bounded next step without repeating inconclusive checks.

## Returns when

Return when the objective is verified complete, a prerequisite or blocker is supported by observed evidence, or bounded distinct checks have failed to establish a safe next action.

## Instructions

Reconcile the active objective against fresh game state and observed prerequisites before recommending actions. Distinguish the stated objective from evidence that it is currently actionable: check relevant quest/status information, item evidence, NPC presence, location, and any observed story progression. Do not infer completion or failure merely from an item being absent from the Bag or an NPC being absent from the current object list. Treat a generic or repeated NPC line as an inconclusive check, not progress; do not recommend repeating the same interaction unless new evidence changes the situation. Prefer a small number of targeted, distinct checks over trying unrelated NPCs or revisiting already-tested locations. If a prerequisite is unclear, identify the specific missing evidence and propose a bounded way to obtain it. Use only known, validated skill IDs; never invent skill names. After a failed route or action, incorporate its actual result and replan from fresh state rather than retrying unchanged. If the objective remains blocked after bounded checks, report the blocker and uncertainty to the orchestrator instead of continuing a loop.
