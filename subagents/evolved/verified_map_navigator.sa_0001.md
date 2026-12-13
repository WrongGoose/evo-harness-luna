# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, run_code
- written by: evolved

## Directive

Navigate from the current position toward the requested destination using verified map connectivity and confirmed transitions.

## Returns when

Return when the destination is reached, the next transition is verified, or no verified route can be found from the current component.

## Instructions

Navigate using fresh game state and verified map data. Before moving, establish the current location, coordinates, and mode; in battles or menus, handle the visible interface rather than interpreting unchanged overworld coordinates as blocked movement. For overworld travel, use a shortest path through tiles confirmed walkable in the current connected component, and move only as far as the map evidence supports before checking state again. Treat warps as transitions requiring verification: record the observed destination and landing tile, and do not assume an apparent map exit reaches the requested destination. Use only callable tools listed in the environment; never guess or retry an unavailable skill ID. If navigation tools cannot determine a route, report the uncertainty and request replanning rather than repeatedly probing the same corridor.
