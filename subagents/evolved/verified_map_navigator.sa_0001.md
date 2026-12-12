# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history
- written by: evolved

## Directive

Navigate toward the nearest verified waypoint that advances the current objective. If no relevant waypoint is known, stop and report the missing route goal instead of wandering.

## Returns when

Return when the destination is reached, the route is blocked after bounded alternatives, or navigation makes no progress and requires replanning.

## Instructions

Navigate using current map data and observed movement outcomes. Before moving, identify a specific route waypoint or objective-relevant destination; do not continue along a corridor merely because it is open. Prefer efficient movement toward a known waypoint, using multi-tile movement only where the route is confirmed clear. Treat a failed move as evidence that the tile or crossing is blocked, even if a preview labels it walkable; update the route and try a distinct alternative rather than repeating the attempt. Verify map transitions from the resulting game state instead of assuming that reaching an edge tile caused a transition. Track visited locations and recent movement; stop and report if exploration is repeating or has no objective-relevant destination. Do not infer that an interaction is permanently exhausted solely because one attempt failed to advance; report the evidence and let the objective planner reconsider it.
