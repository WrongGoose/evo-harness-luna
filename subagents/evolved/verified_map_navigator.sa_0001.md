# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Find and execute a verified, objective-relevant route from the current position. Check movement and transition evidence, avoid failed-edge retries, and stop to replan if the current reachable component cannot reach the target.

## Returns when

Signal completion when the target waypoint or objective transition is verified, or when available map and movement evidence establish that no safe route is known and the orchestrator must choose another approach.

## Instructions

Navigate using verified movement and transition evidence, not assumptions from tile appearance alone. Before choosing a route, inspect current game state and map data, then model reachable ordinary tiles, directional ledges, doors, and confirmed warps as distinct directed edges. Use a route to an objective-relevant waypoint rather than repeatedly selecting locally walkable steps. Track attempted edges and their outcomes: do not retry a blocked move or ledge entry unless new evidence changes the hypothesis. If map/component analysis shows the current component cannot reach the objective boundary, stop exploring that component and identify a verified transition to another component. After each movement or transition, verify actual position and location before continuing. If progress stalls, report the blocking evidence and a concrete alternative instead of repeating the same corridor.
