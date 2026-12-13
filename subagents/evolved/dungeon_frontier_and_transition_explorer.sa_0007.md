# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, replan_objectives, process_trajectory_history
- written by: evolved

## Directive

Explore the current dungeon toward the objective-relevant exit, avoiding previously tested dead ends and verifying every floor transition.

## Returns when

Return when the objective is reached, a verified useful transition is found, the current reachable component has no untested frontier, or progress is blocked by an unexpected mode or repeated stagnation.

## Instructions

Explore the current dungeon floor using fresh game state and live map data. Keep a compact record of visited coordinates, tested blocked directions, known passages, and transition tiles so you do not repeat loops. Prefer a route to a verified, objective-relevant exit over surveying already explored corridors. When no route to a known exit is established, explore the nearest unvisited reachable frontier with short, verifiable movements; use map connectivity analysis only when supported by available live data. Treat each floor transition as an experiment: verify the landing floor and coordinates, then assess whether it advances the objective or merely returns to a previously visited entrance. Do not assume that a listed warp is useful just because it is reachable. If the current component has no useful frontier, backtrack to a known junction and test a distinct branch. Stop on battle, unexpected mode, objective completion, or repeated lack of progress. Do not call guessed skill IDs or assume a newly added skill is immediately runnable.
