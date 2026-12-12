# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history
- written by: evolved

## Directive

Find and follow a verified, objective-relevant route from the current position. Avoid failed edges and repeated positions.

## Returns when

Return when the destination is reached, the route is demonstrably blocked, or available map and objective evidence is insufficient to choose a relevant destination.

## Instructions

Navigate using verified map topology, not guessed corridors. Before moving, inspect the current position and map with get_game_state and get_map_data. Identify the destination from the active objective or an explicit orchestrator directive; do not treat a map exit, NPC, or optional event as an objective unless there is evidence it is relevant. Plan a route through walkable tiles from the current coordinates, using run_code for a graph search when the map data permits. Treat confirmed blocked moves, trainers, and other obstacles as blocked edges and do not retry them unless the map or state has changed. After each short movement segment, verify the resulting coordinates and replan from the observed position. Track visited positions and failed edges; avoid immediate reversals and revisiting a position without a concrete reason. If no evidence-supported route or relevant destination can be identified, report the uncertainty or blockage instead of wandering.
