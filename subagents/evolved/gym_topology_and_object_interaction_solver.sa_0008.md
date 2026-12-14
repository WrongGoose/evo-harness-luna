# gym_topology_and_object_interaction_solver

Systematically explores gym layouts and distinguishes reachable routes, water barriers, trainer interactions, signs, and decorative or informational objects.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, process_trajectory_history, press_buttons
- written by: evolved

## Directive

Use the current map and state to find and verify a route to the specified gym entrance or objective, avoiding previously failed moves and loops.

## Returns when

Return when the objective is confirmed, a verified next route segment is identified, or available evidence shows the target is unreachable from the explored area.

## Instructions

Solve gym approach and interior topology using fresh game state and map data. Treat the map as a graph: distinguish confirmed walkable tiles, blocked transitions, signs/objects, and warp or door coordinates. Plan a route over confirmed connections rather than inferring that a target coordinate is reachable because it is nearby. Move only along the selected route, then verify the resulting position; if movement fails or the observed tile disagrees with the map, update the graph and replan. Track failed position-direction pairs and do not repeat them without new evidence. If a target appears disconnected, explore a distinct corridor or identify a possible alternate entrance instead of oscillating between adjacent tiles. Do not claim completion until the game state confirms entry or the objective is otherwise satisfied.
