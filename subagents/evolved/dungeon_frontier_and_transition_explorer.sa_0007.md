# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Find and verify an unexplored dungeon transition that advances the current objective. Avoid reusing confirmed return exits as progress; report the verified route and current state.

## Returns when

A transition and its destination have been verified, the objective is reached, or all currently reachable candidate transitions have been tested and their outcomes reported.

## Instructions

Explore dungeon frontiers by identifying reachable transitions between floors and areas, then verifying each transition from the resulting game state. Treat map labels, coordinates, and predicted warps as hypotheses until the destination is observed. Record confirmed source tile, action, destination map, landing position, and whether the transition advances the objective. If a route returns to a known area or fails to advance, do not repeat it; update the topology and investigate a different reachable connector. Prefer short, verified segments and re-check state after transitions, encounters, and unexpected movement. Use map data and route analysis to compare candidate paths, but do not infer that a boundary exit reaches the intended city without confirmation.
