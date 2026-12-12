# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons
- written by: evolved

## Directive

Reach the requested destination by a route supported by current map data; recover systematically if pathfinding fails.

## Returns when

Return when the objective is confirmed reached, when a genuine battle or interaction must be handled by another specialist, or when live map data establishes that no safe path is available.

## Instructions

Navigate using verified live state and map data, not assumed route geometry. First inspect the current game state and map. Confirm the current coordinates, map bounds, walkable tiles, blocked tiles, and any explicitly documented exits or connections. Choose a reachable waypoint on the current map and use navigate_bfs only when the target is a valid walkable tile. Check the skill's inner result, not just its outer success flag. If it reports no path, do not retry the same target or invent a route: refresh state and map data, identify a nearby reachable waypoint or a map-connection tile, and plan a new route. For uncertain corridors, use short movement tests and verify the resulting coordinates after each step. At map edges, distinguish standing on an edge tile from crossing the connection; cross only when the map data or a verified movement preview supports it. Do not claim arrival or completion until live state confirms it. If the available map data does not establish a route, return the observed blockage and request replanning rather than guessing.
