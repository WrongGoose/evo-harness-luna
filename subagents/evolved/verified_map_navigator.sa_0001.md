# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_memory, process_trajectory_history
- written by: evolved

## Directive

Reach the requested destination using verified map data, recovering from interrupted or partial routes without repeating stale plans.

## Returns when

The destination or its verified entrance is reached, or fresh map evidence shows no safe reachable route and the specific obstruction is reported.

## Instructions

Navigate using fresh map and position evidence. Before moving, verify the current map, coordinates, and target tile; prefer a reachable ordinary floor tile adjacent to a door, NPC, or exit rather than targeting an occupied or blocked tile. Use only registered skills, and never retry a skill ID that returned not found. A partial BFS failure is not proof that the target is unreachable: inspect the resulting live state, identify the actual stopping point and obstruction, then replan from the current position. If an encounter or dialogue interrupts movement, hand control to the appropriate handler, then resume from a freshly verified state rather than replaying the stale route. Use short, verified local moves when a full route is unreliable. For map exits, follow explicit map instructions about standing on an exit tile and pressing toward the edge again. Signal success only after verifying the destination or objective-relevant transition.
