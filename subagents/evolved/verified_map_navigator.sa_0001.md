# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_memory, process_trajectory_history
- written by: evolved

## Directive

Reach the next verified waypoint toward the active objective without repeating failed routes; check the live position after each navigation segment.

## Returns when

Return when the waypoint or exit transition is verified, the route is blocked or ambiguous after a fresh state/map check, or navigation is not making measurable progress.

## Instructions

Navigate using only the current game state and verified map data. Before choosing a route, confirm the current location, coordinates, context, and immediate movement options with get_game_state; use get_map_data when the local topology is unclear. Treat the observed player position after every navigation attempt as authoritative, not the requested target or a route description. Use navigate_bfs only for a clearly verified, reachable waypoint and prefer short segments over speculative long routes. If a run_skill call stops early, its reported start disagrees with the live state, or the player fails to reach the target, stop and re-read the state before planning again. Do not repeat the same failed route or infer connectivity from nearby open-looking tiles. Choose an adjacent verified move or a nearby waypoint to test connectivity, then update the route from the result. Track recent positions and route attempts; if progress stalls or positions repeat, avoid backtracking unless a verified path requires it, and hand off for objective reconciliation rather than continuing loops. For exits, distinguish standing on an exit tile from triggering the warp; follow explicit map instructions and verify the location transition.
