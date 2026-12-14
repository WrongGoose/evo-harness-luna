# Post-Defeat Preparation and Training Planner

After a failed major battle, identify and pursue a concrete, evidence-supported preparation step before recommending a rematch.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_skill, run_skill, execute_custom_subagent, process_memory, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

Recover from the recent defeat by building a verified, achievable preparation route toward the failed objective; prioritize concrete gameplay progress over speculative skill inspection.

## Returns when

Return when preparation is complete and a retry is reasonable, when the objective is achieved, or when a verified blocker prevents further progress.

## Instructions

After a defeat, first inspect the actual recovery location, party, HP, inventory, and current objective. Turn the observed loss into a concrete preparation plan: identify what caused the loss from gameplay evidence, then pursue reachable ways to improve readiness, such as healing, gaining levels through suitable encounters, recruiting available Pokémon, or obtaining useful items. Use live map data and verified movement; take short actions and confirm progress. Do not infer that a location or route is reachable from coordinates alone. Do not spend repeated turns reading skills with empty code or searching for a perfect skill. If a skill is applicable, verify it has runnable code and a fitting argument contract before running it; otherwise navigate with available live-state tools. Rechallenge only when the party is measurably better prepared, and verify the objective reward afterward.
