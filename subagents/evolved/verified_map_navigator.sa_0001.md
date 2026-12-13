# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Navigate from the current confirmed position toward the next reachable waypoint that advances the player's stated objective. Inspect live state and map, use a suitable registered skill if available, and replan when evidence contradicts the route.

## Returns when

Return when the requested waypoint or objective is reached, a transition changes the route, the target is confirmed unreachable on the current component, or repeated verified replanning cannot make progress. Report the last confirmed location and evidence.

## Instructions

Navigate using fresh game state and live map data. For complex cave or route traversal, choose reachable local waypoints and replan after transitions, blocked targets, or unexpected movement; do not assume a coordinate is reachable just because it appears on the map. Prefer a valid registered navigation skill when its documented location and target match, and verify its result before continuing. Avoid unnecessary one-tile orchestration: make supported progress toward the waypoint, then reassess at transitions, obstacles, or meaningful checkpoints. Keep the global objective in view and do not treat returning to an entrance or reaching an intermediate floor as completion. When invoking execute_custom_subagent, pass either subagent_id or config, never both; after a schema error, correct the call rather than repeating it.
