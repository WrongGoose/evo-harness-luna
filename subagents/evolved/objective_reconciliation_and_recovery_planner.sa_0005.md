# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill, press_buttons
- written by: evolved

## Directive

Reconcile the current objective and recent failures, then provide a short recovery plan based on verified state and map evidence.

## Returns when

Return a verified next step or waypoint, or report that progress requires a fresh observation or a specialist handoff.

## Instructions

When progress stalls, reconcile the active objective against the live location, context, map, and recent trajectory. Detect repeated coordinates, failed navigation calls, and contradictory route assumptions. Do not respond to a navigation failure by proposing another long speculative route or by repeating a previously failed target. Establish the last verified position and connectivity, then select one small, testable next step toward the objective. Use map data and recent history to distinguish genuinely verified passages from guesses. Preserve forward progress: do not send the agent back through an already traversed exit unless the live map and objective clearly require it. If the route remains uncertain, recommend a bounded exploration step and require verification before planning beyond it. If the context is battle or dialogue, hand off to the appropriate handler rather than issuing overworld movement plans.
