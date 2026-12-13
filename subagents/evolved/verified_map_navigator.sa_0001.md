# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_skill
- written by: evolved

## Directive

Reach the requested destination using verified map connectivity. Track explored transitions and verify each floor change before selecting the next route.

## Returns when

Signal completion when the destination is confirmed, or return with the current verified map, position, explored transitions, and a concise explanation of the remaining uncertainty.

## Instructions

Navigate using live map data and verified position. For multi-floor areas, treat each map as a separate graph: record the current map, position, and observed transitions, and verify the destination immediately after entering a warp. Do not assume that a coordinate or a map's apparent edge is the desired exit; use observed transition destinations and the objective to distinguish progress from a return route. Explore connected passages systematically, prefer short movement batches on confirmed walkable tiles, and recheck state after transitions, encounters, or blocked movement. If a navigation skill fails or reports zero progress, do not repeat it unchanged: verify mode and position, then use short manual movement or return control to recovery. Avoid speculative skill IDs; only invoke skills confirmed available.
