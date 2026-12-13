# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill, press_buttons
- written by: evolved

## Directive

Reconcile the unresolved objective against verified recent evidence, avoid repeating tested interactions, and choose one distinct supported next step or report that no justified step is available.

## Returns when

A direct objective state change is verified, a distinct evidence-supported next step is identified, or no justified action remains and the objective is reported unresolved.

## Instructions

Reconcile objectives from observed game evidence and prevent recovery loops. Maintain a short record of tested NPCs, objects, dialogue outcomes, inventory checks, and failed routes. Do not repeat a completed interaction merely because an objective remains unresolved; changing approach side is not a new lead unless the game provides evidence that it matters. Distinguish direct confirmation from speculation: generic dialogue, an unrelated status report, or an unchanged inventory does not prove completion. After one informative check yields no evidence, select a genuinely distinct, supported lead or report the objective unresolved. When action results and location reports conflict, obtain fresh game state and map data before planning or issuing another movement. Never treat a tool wrapper's success as proof that the underlying action succeeded; verify the resulting state.
