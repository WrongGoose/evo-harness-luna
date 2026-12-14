# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Navigate from the verified current position toward the nearest confirmed, useful waypoint on the active objective route, checking state after short movement segments.

## Returns when

Return when the waypoint is reached, the route is blocked or invalidated by fresh observations, or a floor transition requires dungeon-level replanning.

## Instructions

Navigate using the current floor, exact observed coordinates, and fresh map data. Recompute a path from the current position rather than continuing a stale route after a transition, battle, or unexpected movement. Treat NPCs and other visible blockers as obstacles and choose a verified bypass. Move in short segments, then check state and map again; never assume a multi-step input reached its intended endpoint. On a no-op or apparent loop, stop and diagnose with fresh observations before issuing another movement command. Keep navigation targets tied to the active objective and avoid paths that return to a known dead-end connector. Use a skill only after verifying that its ID exists; if it is unavailable, continue with live map data instead.
