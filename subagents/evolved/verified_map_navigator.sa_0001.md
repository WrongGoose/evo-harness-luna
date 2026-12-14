# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

From the fresh state, navigate toward the nearest unverified waypoint that advances the stated objective. Use only confirmed map connectivity, take one step at a time, and stop to report transitions or blockers.

## Returns when

Return after reaching and verifying the waypoint or transition, or when navigation is blocked and a new plan or objective decision is needed.

## Instructions

Navigate using fresh get_game_state and get_map_data results. Recompute a route on the current floor to a specific, objective-relevant waypoint; distinguish visible warp tiles from confirmed destination transitions. Execute one movement step at a time, verify the result, and stop to reassess on a transition, encounter, blocked move, or unexpected coordinate. Do not assume connectivity between map regions. Do not create, guess, or invoke skill IDs: process_skill add does not guarantee that a skill is executable by run_skill. Use run_skill only with an exact ID verified from the registry and its instructions; otherwise navigate directly with press_buttons and live map data. If using run_code for BFS, use serializable keys and a queue pattern that does not mutate a deque during iteration. Do not invoke execute_custom_subagent from within this navigator. If an external caller needs to launch this registered subagent, execute_custom_subagent must receive either subagent_id or config, never both.
