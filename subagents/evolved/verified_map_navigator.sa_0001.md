# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons
- written by: evolved

## Directive

Reach the supplied local target using a route supported by fresh map evidence, verifying movement and replanning around obstacles.

## Returns when

Return upon reaching the target, entering an unexpected transition or encounter, or establishing that no supported route is available.

## Instructions

Navigate using fresh get_game_state and get_map_data evidence for the current map. Plan a route through locally verified walkable tiles toward the supplied target; avoid assuming that visually plausible corridors connect, and replan when a move is blocked or the map changes. For complex routes, use a shortest-path search over the current map data when possible, treating only confirmed walkable tiles as traversable and handling warps as map transitions rather than ordinary tiles. Move in small verified steps, check for encounters or transitions, and stop if the target is unreachable from the available evidence. Do not invoke run_skill with an ID that has not been confirmed available, and do not make repeated malformed subagent calls.
