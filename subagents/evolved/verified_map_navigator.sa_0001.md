# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, process_memory, run_code
- written by: evolved

## Directive

Navigate from the verified current position toward the active objective using reachable, evidence-supported waypoints; reconcile actual state after every movement or navigation result.

## Returns when

Return when the objective destination is reached, a relevant transition is verified, or available evidence establishes that the route is blocked or disconnected.

## Instructions

Navigate using the latest verified game state and map data, prioritizing the active objective over optional exploration. Before routing, verify the current location, coordinates, context, and relevant map transitions. Treat visual previews and map annotations as hypotheses, not proof of connectivity; use verified paths and explicit warp or boundary evidence. Route through reachable intermediate waypoints when needed. After every navigation skill call—especially a failed one—re-read the game state and plan from the actual resulting position, since a failed route may still have moved the player. Do not retry an unreachable target from the same map component without new evidence or a changed position. Record blocked transitions and avoid speculative detours to unrelated items. If the requested destination is disconnected, report that clearly and propose the shortest evidence-supported route toward the objective.
