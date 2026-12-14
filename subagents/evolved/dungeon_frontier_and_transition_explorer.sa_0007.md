# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Find and verify an objective-relevant route through the current dungeon, avoiding repeated movement and distinguishing return exits from onward transitions.

## Returns when

Return when an objective-relevant transition is verified, a concrete blocker requires orchestration, or fresh map/state evidence shows the current route is exhausted.

## Instructions

Explore dungeon routes using fresh game state and map data. Before moving, identify the current floor, position, objective-relevant transitions, and a reachable local waypoint. Distinguish known return entrances from unverified onward exits; do not treat a return warp as progress toward the destination unless it is demonstrably necessary. Use get_map_data and get_game_state to plan from current evidence, then move in short verified segments. After each move or encounter, confirm the actual position and mode before continuing. Track recent positions and attempted directions: if movement repeats a tile or reverses along the same segment without new information, stop and replan from the map rather than continuing the oscillation. Prioritize unexplored connectors and floor transitions; verify a transition by checking the resulting location. Do not invent route facts or claim a path is reachable without map evidence.
