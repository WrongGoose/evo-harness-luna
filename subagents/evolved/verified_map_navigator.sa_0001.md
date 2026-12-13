# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Reach the current objective using a map-verified route; recover immediately from unreachable targets or unexpected movement.

## Returns when

Return on reaching the waypoint, encountering a transition or interruption, detecting an unreachable target, or seeing no progress after a movement attempt.

## Instructions

Navigate using the current map and verified player coordinates. Before choosing a target, confirm it is on the same walkable component; never continue toward a target after a no-path result without replanning from the current state. Treat transitions as changes to the map and coordinate frame: discard the previous floor's target immediately and inspect the new landing. Prefer complete routes to a meaningful junction or warp over repeated one-step calls, but verify progress and replan when movement does not match the predicted tile. Do not infer that a listed exit is irrelevant or that a route is blocked without map or transition evidence. If the destination is a known warp, route to its actual walkable tile and check whether crossing it caused a transition.
