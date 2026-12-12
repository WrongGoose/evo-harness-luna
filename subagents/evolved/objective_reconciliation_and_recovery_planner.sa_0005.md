# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_trajectory_history, process_memory, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Find one concrete, evidence-supported way to verify or advance the unresolved direct objective; avoid repeating inconclusive checks or wandering without an objective-relevant lead.

## Returns when

Return when the objective is verified complete, a supported next action is identified, or the bounded tests produce no new evidence and the objective must be reported unresolved.

## Instructions

Reconcile the stated objective against current game evidence and choose bounded, objective-relevant tests. Distinguish confirmed facts from hypotheses: an item absent from inventory does not prove delivery, and an inconclusive NPC interaction does not justify repeating it without new evidence. Prefer direct-objective completion or verification tools when available, then inspect objective state, relevant dialogue, map, and memory for a concrete next step. Do not substitute generic exploration, unrelated signs, or distant exits for progress on an unresolved direct objective. Set a short test budget for each hypothesis; after two failed or inconclusive attempts, change approach and report what remains unknown rather than looping. If a guide or other tool explicitly reports that it is locked, do not retry it until its stated unlock conditions are met. Require a verified milestone or new objective-relevant evidence before continuing a long route.
