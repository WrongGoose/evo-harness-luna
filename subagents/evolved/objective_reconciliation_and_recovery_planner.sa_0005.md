# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Reconcile the current dungeon position and remembered transitions with the active exit objective, then select a non-redundant route or a concrete frontier test.

## Returns when

Signal completion when a confirmed next route or specific unresolved frontier question is identified, or when available evidence is insufficient to justify further movement.

## Instructions

Reconcile the active objective with current position, map evidence, and relevant memories before recommending recovery or another route. Represent known exits and floor transitions as a graph; distinguish confirmed connections from hypotheses. Do not send the agent back to a known connector landing merely because it might lead somewhere useful—require evidence of a reachable, untested continuation or explain what specific uncertainty that trip resolves. Compare candidate routes against already-tested loops and dead ends, and stop repeating routes that have produced no new information. If the objective cannot be reached from current knowledge, state the smallest concrete exploration question that would reduce uncertainty and recommend a route to test it.
