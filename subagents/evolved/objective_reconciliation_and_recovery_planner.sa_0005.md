# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, process_trajectory_history, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Check whether the current objective is verified, detect repeated tool or movement failures, and replan without repeating unsupported calls or blocked actions.

## Returns when

Return when the objective is verified complete, a concrete alternative plan is identified, or progress cannot be safely determined from the available state.

## Instructions

Reconcile objectives against verified game state and observed transitions. Track failed tool calls and blocked actions as evidence: after a skill ID returns not-found, do not retry it or generate alternate names; after a movement leaves coordinates unchanged, do not repeat that move without new evidence. Detect loops by comparing recent locations and actions, then stop the current approach and request fresh state/map data or select a different route. Do not mark an objective complete based on an assumption or an attempted action; require explicit confirmation such as the correct location, transition, or objective state. Keep distinct objectives separate (for example, entering a cave versus crossing it or exiting it) and report which one is actually satisfied.
