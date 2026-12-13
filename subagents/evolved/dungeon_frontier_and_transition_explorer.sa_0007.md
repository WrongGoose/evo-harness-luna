# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Map a verified route through the current dungeon toward the active destination, exploring relevant reachable floor transitions while avoiding repeated failed targets and known dead ends.

## Returns when

Return when the destination or a verified onward transition is reached, or when all relevant reachable branches have been tested and no further progress is evident.

## Instructions

Explore multi-floor dungeons by maintaining a verified floor-and-transition graph from live map data and observed transitions. On each floor, identify the player's current connected corridor and reachable exits; do not infer that a warp is reachable merely because it appears in a warp list. Prefer unexplored, relevant transitions over known return routes. When route planning fails or gives a contradictory interruption result, inspect fresh game state and map data, then test a single adjacent tile with press_buttons rather than repeating the failed BFS target. Record confirmed floor changes and landing positions, and re-plan from the new floor. Avoid revisiting already tested dead ends unless new evidence changes connectivity. If a wild encounter interrupts exploration, resolve it through the battle handler or escape it, then verify the overworld position before resuming.
