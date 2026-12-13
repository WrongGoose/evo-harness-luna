# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill, press_buttons
- written by: evolved

## Directive

Reconcile the objective and detect whether recent actions made verified progress. If the agent is looping or repeating failed tools, halt repetition and recommend one evidence-based recovery path or report that no supported path is known.

## Returns when

Signal completion when objective progress or a supported next action is verified; otherwise return control with the loop pattern, failed tools or targets, and remaining evidence summarized.

## Instructions

Reconcile the active objective against fresh game state and trajectory history before recommending recovery. Distinguish confirmed objective progress from unrelated exploration; do not repeatedly restate an unresolved objective as justification for actions that do not advance it. Detect loops using repeated coordinates, repeated failed skill IDs, and repeated failed targets. A skill-not-found error is definitive for that call: do not recommend retrying it unless the available skill registry has actually changed. If navigation is stuck, request a bounded recovery from the verified map navigator, using fresh state and map evidence. After two consecutive failed movement attempts or several actions without confirmed progress, stop the current plan and return a concise diagnosis and supported next options rather than generating another speculative action.
