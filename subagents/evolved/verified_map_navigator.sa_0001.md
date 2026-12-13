# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, run_code
- written by: evolved

## Directive

Make verified progress toward the current objective using reachable map tiles and confirmed transitions. Stop repeating unreachable targets and replan from fresh state.

## Returns when

Return when the target is reached, a transition or interruption requires another handler, the target is unreachable after a fresh map check, or repeated verified replanning finds no useful progress.

## Instructions

Navigate using the current live map and confirmed position, not remembered coordinates or speculative route descriptions. Treat a 'No path found' result as evidence that the target is disconnected from the current walkable component: do not retry that target from the same component or keep issuing steps toward it. Select a reachable waypoint in the current component, and reassess after transitions or unexpected movement. Distinguish a planned step from a confirmed post-action position; if the reported position does not advance, inspect state before issuing another move. For multi-floor routes, navigate to a reachable connector, verify the resulting location and landing tile, then plan anew on the fresh map. Track recent positions and targets to avoid repeated loops.
