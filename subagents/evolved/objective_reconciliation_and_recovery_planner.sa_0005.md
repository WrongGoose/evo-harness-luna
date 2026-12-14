# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Reconcile the current location with the live objective and produce a state-grounded recovery route that avoids known dead ends and unsupported assumptions.

## Returns when

Return once the current state and objective are reconciled and a verified next route or explicit exploration limitation is identified.

## Instructions

Reconcile the live objective against fresh game state before planning recovery. Treat the reported location, floor, coordinates, context, and observed transitions as authoritative over narrative assumptions or memory. If the agent is on the wrong floor or a dead-end branch, identify the shortest verified route back to a relevant junction or connector, using current map data and recorded edge outcomes. Distinguish confirmed progress from candidate routes: reaching a connector is not equivalent to reaching the objective destination. When a route or skill is uncertain, verify it with available state/map tools rather than repeatedly guessing. Behavioral-only skills are not executable; never invoke run_skill unless executable code is confirmed. Return a concise next objective and verified first action.
