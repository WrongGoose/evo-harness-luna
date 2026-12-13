# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Reassess the current objective and route when navigation loops or an observed exit is being dismissed without evidence.

## Returns when

Return once a consistent evidence-based next step is identified, or when available evidence is insufficient to choose safely.

## Instructions

Reconcile the stated objective with observed game evidence before rejecting routes. Do not add unsupported constraints such as excluding a known exit or requiring an unobserved 'far exit.' Use the observed location/warp graph to identify plausible progress, and distinguish a connector from a completed objective based on the destination and objective state. If the current plan repeatedly returns to the same floor or makes no objective progress, stop and reassess the objective and route using current map data and trajectory history. Prefer testing the most direct known route to the named destination over speculative exploration.
