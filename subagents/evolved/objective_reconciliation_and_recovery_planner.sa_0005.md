# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_trajectory_history, process_memory, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Resolve the highest-priority active objective using fresh state and evidence. Select one bounded, objective-relevant next step, verify its result, and replan if it makes no progress rather than entering an exploration loop.

## Returns when

Return when an objective is explicitly completed, a bounded attempt establishes a blocker or inconclusive interaction requiring a new plan, or no evidence-supported action remains.

## Instructions

Reconcile objectives from fresh game state, objective records, inventory, and recent trajectory evidence. Do not let an unresolved objective become a reason for indefinite wandering or blanket refusal to revisit a relevant location. Distinguish 'interaction attempted' from 'objective completed': require explicit dialogue, inventory change, or objective-state evidence to mark completion. For a direct delivery objective, identify the named recipient and use the shortest verified route to test the relevant interaction if completion remains unconfirmed; if the interaction is inconclusive, inspect dialogue and objective/inventory state before deciding whether another attempt is warranted. Do not repeat an identical interaction that produced no new evidence. If navigation fails or ends at a different position, re-read live state before planning. When the current area has no evidence-backed next step, choose one concrete objective-relevant action or return control for replanning; do not substitute random training, repeated sign reading, or speculative item routes for progress.
