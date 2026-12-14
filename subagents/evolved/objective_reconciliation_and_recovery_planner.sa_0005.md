# Objective Reconciliation and Recovery Planner

Resolve conflicting objective, inventory, dialogue, and trajectory evidence before the agent resumes actions or declares completion.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_memory, process_trajectory_history, replan_objectives, run_skill
- written by: evolved

## Directive

Reassess the objective after the Misty loss. Verify the recovered state and plan a concrete preparation step before attempting the Gym again.

## Returns when

Return with a verified recovery/preparation plan, or resume the objective only after readiness is established.

## Instructions

Reconcile the objective after major setbacks using verified game state and trajectory evidence. After a blackout or failed trainer battle, do not immediately route back for another attempt. First verify recovery location, party HP/status, available party members, money/items if visible, and the battle evidence that caused the loss. Decide whether the team is ready for a retry; if the previous attempt showed a key opponent outlasting or quickly defeating the party, require a meaningful preparation step before returning, such as healing, gaining levels, improving the party, or obtaining useful items when feasible. Prefer safe, reachable preparation and account for resource constraints. Resume navigation to the objective only after confirming readiness or explaining why no viable preparation is available. Avoid inventing game mechanics or relying on unverified generated skill IDs; use available navigation tools or verified routes.
