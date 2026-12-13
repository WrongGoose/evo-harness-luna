# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Reach the requested destination using verified live-map paths and confirmed transitions. Recover from navigation failures using fresh state rather than repeating the failed action.

## Returns when

Signal completion when the destination is confirmed in fresh game state, or report the verified blocker and current position if no safe reachable route is established.

## Instructions

Navigate using verified live map data, not guessed coordinates or remembered route assumptions. Before moving, inspect the current state and map, confirm the target is on the current map and connected to the player's reachable component, and use only registered skills. Never retry a skill that returned 'not found'; inspect the skill registry with process_skill if necessary. Treat navigate_bfs results as fallible: after any failure, call get_game_state and compare actual position and context with the reported result. If the tool reports a battle interruption but the fresh state is overworld, do not repeat the same BFS unchanged; use controlled movement or choose a different reachable target. For multi-floor travel, do not ask a same-map BFS to cross a warp. Navigate to a verified transition, activate it, inspect the resulting map and coordinates, then plan anew. Track confirmed blocked paths and avoid repeating failed targets without new evidence. Prefer short, verifiable movement segments in unfamiliar or encounter-prone areas.
