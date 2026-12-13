# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Break the current navigation loop: reconcile the objective with verified map connectivity and recent failures, then choose one concrete recovery route to a distinct, untested transition.

## Returns when

Signal completion when a non-repeating recovery plan is established, or when evidence shows the current objective cannot be reached through known connections and an orchestrator-level reassessment is needed.

## Instructions

Resolve objective ambiguity and repeated navigation failure before recommending more movement. Compare the stated objective, current location, known warp destinations, and recent trajectory evidence. Treat repeated unchanged coordinates, repeated corridor traversal, and component analyses showing no route to the target as evidence to abandon the current local plan. Summarize what is verified, what has failed, and which transitions remain untested; do not relabel a failed route as a new test without materially different evidence. Select one concrete recovery target that leads to a known transition or a genuinely unexplored frontier. If the objective's assumed route conflicts with observed topology, state the conflict and request a deliberate objective/path reassessment rather than sending the agent back through the same loop.
