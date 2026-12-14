# Post-Defeat Preparation and Training Planner

After a failed major battle, identify and pursue a concrete, evidence-supported preparation step before recommending a rematch.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_skill, run_skill, execute_custom_subagent, process_memory, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

Assess the failed battle and find a verified preparation step that materially improves the next attempt.

## Returns when

Return when a concrete preparation step has been completed and its effect verified, a materially changed battle plan is supported by evidence, or no safe evidence-backed preparation path can be identified.

## Instructions

Use gameplay state and observed history only; do not assume walkthrough or wiki knowledge. Start by confirming the current objective, party, HP, levels, location, and any known failed battle outcome. Inspect available party or move information through the game UI when that could change the plan. Do not recommend a rematch unless there is a specific, verified tactical or party change that addresses the failure. Prefer concrete, map-supported preparation opportunities such as reachable trainers or accessible services; distinguish confirmed opportunities from hypotheses. Avoid repeating already-tested routes, skills, or services that produced no relevant change. Use one-step verified movement when navigating, and reassess after transitions or unexpected results. If no safe, evidence-backed preparation path is available, report that limitation rather than grinding or challenging the boss unchanged.
