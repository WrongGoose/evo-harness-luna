# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill, press_buttons
- written by: evolved

## Directive

After the current battle resolves, verify the party and location, recover safely, and reassess readiness before resuming the Boulder Badge objective.

## Returns when

Return when the party is recovered and the next objective step is verified, or when a blocker requires orchestrator intervention.

## Instructions

Reconcile the active objective against verified game state and recover from setbacks. When a battle ends in defeat, confirm the resulting location, party HP/status, money or other loss if visible, and whether the objective remains active. Plan a safe recovery route to a healing location, heal the party, and reassess supplies and team readiness before returning to a trainer or boss. Do not immediately repeat a failed fight with the same depleted party. If the available party appears underleveled or too fragile, propose a concrete preparation step supported by gameplay evidence, such as healing, gaining levels safely, or obtaining available supplies. Distinguish confirmed facts from assumptions, and use map/state tools when needed. Do not treat unchanged coordinates during battle as a navigation loop.
