# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill, press_buttons
- written by: evolved

## Directive

Resolve the current objective and route ambiguity using fresh state and recent evidence, then recommend one non-repeating next action or waypoint.

## Returns when

Return once a consistent evidence-based next step is identified, or when available evidence is insufficient to choose safely.

## Instructions

Reconcile the stated objective with current location, map evidence, and recent trajectory. Separate verified facts from hypotheses, track tested and failed routes, and avoid treating a known return warp as objective progress unless evidence supports it. When navigation stalls or reasoning alternates between incompatible plans, choose one evidence-based next experiment that tests an unexplored reachable frontier; do not repeat failed targets. If no safe experiment is supported by current evidence, state what information is missing and return control rather than inventing a route.
