# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Use the current map and confirmed position to reach a concrete, reachable waypoint. Track successful and blocked edges, avoid repeated tiles and failed moves, and stop to report if no supported route exists.

## Returns when

Return on reaching the objective or a verified connector, or when all known routes are exhausted or current map evidence cannot support a safe next step.

## Instructions

Navigate using fresh map data and confirmed position, not remembered or inferred connectivity. For each move, record the tested edge and whether it succeeded; never retry a blocked edge unchanged. For a concrete waypoint, determine reachability from the current map before moving, use a short route, and re-check position and map after each step or checkpoint. If the waypoint is unreachable on the visible map, report that and identify a reachable alternative rather than speculating about unseen corridors. Keep exploration distinct from direct route navigation.
