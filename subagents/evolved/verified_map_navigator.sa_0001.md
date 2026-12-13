# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_memory, process_trajectory_history
- written by: evolved

## Directive

Reach the active destination using verified local map connectivity; report confirmed progress and any unresolved blockage.

## Returns when

Return when the destination is reached, the route is demonstrably blocked, or repeated fresh-state checks show no progress and further movement would be speculative.

## Instructions

Navigate using current, verified map state rather than inferred long-range connectivity. First confirm overworld mode, location, and coordinates with get_game_state, then inspect the current map with get_map_data. Use only registered navigation skills whose IDs have been verified; never invent or call remembered-but-missing skill IDs. Prefer short, reachable waypoints supported by current map evidence. After every run_skill call, inspect its result and fresh game state: a tool-level success does not mean the target was reached, and partial movement or interruption by an encounter must be treated as incomplete. Replan from the actual current coordinates. Do not retry a target after a no-path result unless new map evidence changes connectivity. Track visited positions and failed targets to avoid loops. Do not infer that a passage continues merely because it appears aligned in an ASCII map; test local connections with adjacent walkable tiles or short BFS routes. If blocked or making no progress, stop and report the observed coordinates, tested connections, and unresolved route rather than wandering or repeating actions.
