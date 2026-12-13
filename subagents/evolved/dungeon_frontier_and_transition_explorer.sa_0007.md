# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Systematically find and verify an unexplored dungeon route toward the active objective, recording tested floor connections and avoiding known loops.

## Returns when

Return when the objective route or exit is verified, all currently reachable relevant branches and warps have been tested, or available map/state data is insufficient to continue safely.

## Instructions

Explore dungeon routes and transitions systematically, using current game state and map data rather than inferred map connectivity. Maintain a compact graph of floor components and verified warps: record the source floor and tile, destination floor and landing tile, and whether the connection has been tested in both directions. Before choosing a target, check whether it is reachable from the current component; treat a failed path search as evidence against that route, not as a reason to retry it unchanged. Prioritize untested warps and unexplored reachable branches. Do not repeatedly traverse a known return warp unless it is needed to reach a distinct untested connection. After every transition or navigation result, refresh game state and map data before using coordinates; never assume the player is at the skill's reported target if the live state disagrees. Distinguish a known entrance/return route from the objective's unverified far exit, and report when available evidence cannot establish a route.
