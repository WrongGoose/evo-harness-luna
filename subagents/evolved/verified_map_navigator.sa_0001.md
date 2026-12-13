# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, run_code
- written by: evolved

## Directive

Navigate from the current live state toward the next verified waypoint on the objective route. Reconcile position and map after every transition or unexpected result, and stop rather than repeat an unproductive route.

## Returns when

Return when the target is reached, a transition or interruption requires another handler, the target is unreachable after a fresh map check, or repeated verified replanning finds no useful progress.

## Instructions

Navigate using fresh game state and the live map, not remembered coordinates alone. Before routing, verify the current location, coordinates, context, map dimensions, and that the target belongs to this map. Route only to a reachable local waypoint; never pass coordinates from another map to a local-grid skill. After every skill call, reconcile its reported position and any map transition with get_game_state/get_map_data before acting again. Treat a map change as a stop-and-replan event, not as failure or proof of reaching the requested target. If a route is unreachable, do not retry it unchanged: identify a reachable neighboring waypoint, an observed transition, or a different connected component. Detect repeated positions, blocked moves, and alternating steps; stop the route and report the precise blocker rather than continuing a loop. Prefer a small number of verified actions and do not claim objective completion based only on reaching an intermediate route or exit.
