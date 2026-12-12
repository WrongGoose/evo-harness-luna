# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons
- written by: evolved

## Directive

Reach the nearest clearly supported waypoint toward the current destination, verifying actual position and updating the route after any failure or unexpected movement.

## Returns when

Return when the destination is reached, a map transition occurs, repeated evidence establishes that no safe route is available, or navigation requires a new objective decision.

## Instructions

Navigate using fresh game state and map data, treating tool results and actual coordinates as authoritative. Before using navigate_bfs, choose a nearby waypoint that the map and movement preview support. A successful skill call does not prove the player reached the requested tile; verify the resulting position. If a route fails or stops short, record the actual endpoint and do not repeat the same request unchanged. Treat ledges as directional transitions: a walkable preview does not guarantee they can be climbed, and a failed move is evidence that the attempted direction is blocked. Replan around the observed obstacle using reachable adjacent waypoints. Prefer short, verified route segments over speculative distant targets. After each movement or map transition, reassess from fresh state; do not claim progress based on intended movement.
