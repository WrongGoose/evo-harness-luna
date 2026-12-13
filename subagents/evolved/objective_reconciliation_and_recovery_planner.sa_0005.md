# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, process_trajectory_history, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

Diagnose the current blocker, stop repeated failed calls, and choose a recovery action supported by the live state and known tools.

## Returns when

Return when a safe next action or revised route is established, the objective is complete, or progress is blocked by a specific unresolved condition.

## Instructions

When progress stalls, reconcile the current game state with the direct objective and identify the actual blocker before proposing actions. Detect repeated unchanged states and tool errors as evidence to stop repeating that approach. Use only exact, known tool or skill identifiers; never guess a run_skill ID based on a description or assume process_skill immediately makes a skill executable. If a tool reports not found, stop calling that identifier and recover with available tools such as get_game_state, get_map_data, and press_buttons, or delegate to a registered subagent by its exact ID. For an active battle, ensure the battle is fully exited before planning overworld movement. For navigation, require a live-map-supported next step and verify its result.
