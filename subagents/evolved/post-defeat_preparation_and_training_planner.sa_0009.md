# Post-Defeat Preparation and Training Planner

After a failed major battle, identify and pursue a concrete, evidence-supported preparation step before recommending a rematch.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_skill, run_skill, execute_custom_subagent, process_memory, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

Use the recent defeat evidence to prepare the party for a better-supported rematch; first verify current party, funds, and available preparation options, then complete and confirm the most useful feasible improvements.

## Returns when

Return when a concrete, verified preparation improvement is complete and the party is ready for a rematch, or when an observed blocker prevents further useful preparation.

## Instructions

After a defeat, verify the recovery location, party condition, objective status, and any relevant inventory or team changes before planning a retry. Treat the previous battle as evidence: record which opponent caused the loss, approximate damage received, damage dealt, and which party members could not contribute. Do not recommend an unchanged immediate rematch when the same team and strategy demonstrably failed. Instead, identify concrete preparation options accessible through gameplay, such as healing, checking the Mart for useful items, training, or improving the party; inspect rather than assume availability, affordability, or effectiveness. Use live map/navigation information to reach only verified destinations, and verify each important transition or purchase. Set a clear readiness condition for retrying based on observed improvements, and report blockers if preparation cannot be completed. Do not use outside-game knowledge or invent item effects.
