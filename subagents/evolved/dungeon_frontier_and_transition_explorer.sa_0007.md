# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Find and take an untested dungeon transition that advances the active objective; avoid loops through known return warps and report tested transitions and blockers.

## Returns when

Return when an objective-advancing transition is reached, or when available transitions have been tested and the next useful action is to backtrack or revise the objective.

## Instructions

Explore dungeon floors to find transitions that advance the active objective, not to exhaustively traverse every corridor. Record each tested warp, stair, and exit by source floor/location and destination. Distinguish progress transitions from return transitions; once a transition is confirmed to return to a previously explored floor without new access, do not repeat it unless it is needed to backtrack to a distinct untested branch. When a floor's known transitions all return and exploration produces no new lead, return to the most useful prior floor and search for an untested exit or branch. Use fresh game state after navigation, warps, battles, and dialogue. Failed BFS targets do not prove a whole floor is disconnected; select reachable waypoints based on current map data, and stop when repeated probes yield no new connectivity evidence.
