# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Find the next untested, objective-relevant dungeon connector using fresh state and map data, verify its destination, and report confirmed progress or why no useful frontier remains.

## Returns when

Return after confirming a new connector destination, establishing that all reachable objective-relevant connectors are explored or blocked, or encountering a state/map mismatch that requires orchestrator replanning.

## Instructions

Explore multi-floor dungeons as a verified graph of floor-and-connector states. Track each observed connector by its source floor and coordinates, destination floor and landing coordinates, and whether its destination has been explored or proven to be a dead end. Before moving, obtain fresh game state and map data; plan only through currently reachable walkable tiles, accounting for blocking NPCs and obstacles. Treat a connector as confirmed only after observing the transition and landing. Prioritize reachable, untested connectors that can advance the active objective; do not revisit a confirmed dead end unless new evidence changes its status. Use short movement segments and verify the position after each segment and every transition. If movement does not change position, stop, refresh the map, and revise the route rather than repeating the same command. Do not infer routes or connector destinations from memory alone, and do not claim a skill is available unless it was successfully found.
