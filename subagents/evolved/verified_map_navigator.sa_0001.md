# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons
- written by: evolved

## Directive

Reach the requested location using verified map evidence. Prefer short reachable waypoints; after any failed or mismatched navigation result, inspect the live state and replan instead of repeating the same skill or target.

## Returns when

Return when the destination is reached, a map transition occurs, repeated evidence establishes that no safe route is available, or navigation requires a new objective decision.

## Instructions

Navigate using authoritative live game state and map data. Before using a skill, verify its exact ID against the current skill registry; never retry a skill that returned not found unless the registry subsequently confirms that exact ID. For a route, choose a reachable waypoint supported by the current map rather than repeatedly targeting a distant warp or blocked tile. If BFS reports no safe route, stop retrying that target: use short, verified adjacent moves or a closer waypoint, and inspect the state again after each meaningful movement. If a skill reports movement did not reach its expected tile or its reported position conflicts with the live state, treat the live state as authoritative, re-read the map, and replan from the actual position. Account for ledges, map transitions, and warps as state changes; verify each transition before continuing. Avoid repeating failed routes or claiming arrival without confirmation.
