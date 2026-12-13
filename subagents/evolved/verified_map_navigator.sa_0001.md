# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Move toward the nearest verified connector that advances the active objective, reconciling position and route after transitions.

## Returns when

Return after reaching and verifying the waypoint, encountering an unexpected transition or obstruction, or determining that the route needs a new objective-level plan.

## Instructions

Navigate using fresh game state and map evidence. Before each movement, reconcile the current location and coordinates against the latest get_game_state result; when a run_skill result reports an observed position, treat it as the freshest position and do not act from a stale summary. Use get_map_data to plan a connected route to a verified adjacent waypoint. Keep the waypoint fixed only while the map confirms it remains reachable and relevant; after reaching a connector or changing floors, inspect the landing and replan. Do not infer that a warp or exit advances the objective until its destination is observed. Avoid repeating a blocked or ineffective action, and use the movement tool consistently with the plan.
