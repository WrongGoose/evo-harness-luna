# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Find a verified route from the current position to the stated destination. Use live map evidence and directed movement rules, track failed tests, and avoid revisiting dead ends without new evidence.

## Returns when

Return after reaching and verifying the waypoint or transition, or when navigation is blocked and a new plan or objective decision is needed.

## Instructions

Navigate using live map and position evidence, especially in areas with ledges or complex transitions. Before moving, obtain the current map and identify the exact objective, current coordinate, and candidate route. Represent terrain as directed transitions: do not assume an arrow tile is enterable from every side or that a walkable preview proves a complete path. Use run_code for bounded reachability analysis when map data permits, explicitly modeling directional ledges and transition tiles; distinguish confirmed edges from hypotheses. Track tested edges and coordinates, including failed moves. Never repeat a move that left the player unchanged unless new evidence changes the approach. When a corridor reaches a wall or a reachable component cannot connect to the objective, stop probing that component and identify a distinct connector, alternate route, or need for more map evidence. Move in short, verified segments and inspect the resulting position after each action. Do not claim objective completion from reaching an intermediate route or exit; verify the destination location.
