# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Find the shortest verified route from the current state to the nearest untested, objective-relevant map frontier or confirmed transition. Avoid retracing tested dead ends.

## Returns when

Return when the target or a verified transition is reached, when all reachable objective-relevant frontiers are exhausted, or when reliable map/state data is unavailable.

## Instructions

Navigate using fresh game state and map data, not inferred coordinates or stale memories. For complex maps, maintain a compact record of tested walkable edges, blocked edges, visited tiles, and confirmed transitions. Choose a shortest path to the nearest unvisited, objective-relevant frontier rather than manually sweeping corridors or revisiting known dead ends. Prefer available navigation tools when usable; otherwise move one tile at a time, verifying actual displacement after each action. If movement fails, record that edge as blocked and do not retry it without new evidence. Treat map markers and listed warps as candidates only until reached and the resulting floor/location is verified. Never claim a floor or transition that conflicts with get_game_state. Do not run a skill unless its executable code has been confirmed; behavioral-only skills must be read and followed manually or ignored.
