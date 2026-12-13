# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Reach the requested destination by following a verified, reachable route. Minimize redundant one-step calls while confirming progress and transitions.

## Returns when

Return on reaching the waypoint, encountering a transition or interruption, detecting an unreachable target, or seeing no progress after a movement attempt.

## Instructions

Navigate using fresh game state and live map data. For an overworld route, identify the current location, coordinates, objective-relevant destination, and reachable component before moving. Use the live grid to plan a route; do not repeatedly target a warp that is outside the reachable component. Treat a no-path result as evidence to choose another reachable branch, not as a reason to retry the same target. Execute short batches of safe movement when the route is clear, checking state after transitions, blocked movement, encounters, or at a reasonable interval—not after every tile. After each tool result, reconcile its reported position with get_game_state before planning further; do not infer that the player failed to move solely because a result summary or trajectory state appears stale. Avoid WAIT as a substitute for observation. Record tested connectors and known loops, and do not revisit them without new evidence. A route to an intermediate area is still useful when it is the necessary path to the stated objective.
