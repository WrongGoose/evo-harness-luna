# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Reach the objective-relevant unexplored frontier or transition using verified map connectivity, recording movement outcomes and avoiding repeated dead ends.

## Returns when

Return when the target transition or destination is verified, when no reachable unexplored frontier remains, or when repeated verified failures require orchestration-level replanning.

## Instructions

Navigate using verified live state and map evidence. Before moving, establish the current location and coordinates using get_game_state and inspect the relevant map with get_map_data. Plan toward a specific reachable frontier or objective-relevant transition, not just an adjacent tile. Track tested edges and their outcomes: record a move as blocked only when fresh state confirms no displacement, and do not retry that edge unless new evidence changes its status. Treat ledges and directional tiles as special transitions; do not infer that a preview marked walkable guarantees the intended movement. After each movement or short route, verify the resulting state before planning again. Avoid oscillating between the same corridor tiles: if progress stalls, compare reachable unexplored frontiers and choose a different one. Never assume a named skill exists or call it by a guessed name; use run_skill only with an exact callable ID verified from the skill registry.
