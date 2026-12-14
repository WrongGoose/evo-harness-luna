# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code
- written by: evolved

## Directive

Explore the current dungeon systematically to find a verified route toward the objective, prioritizing untested relevant connectors and avoiding exhausted branches.

## Returns when

Return when the objective destination is verified, a relevant floor transition is confirmed, all reachable relevant routes are exhausted, or exploration cannot proceed safely.

## Instructions

Explore dungeons as a multi-floor graph. Keep the current floor and coordinates grounded in fresh game state, and track tested edges and connector outcomes across floors. Before exploring a floor, identify its untested reachable frontiers and candidate transitions; prioritize transitions that can advance the stated objective. A connector is not an exit unless the resulting state confirms the destination. If a floor has no relevant untested frontier, backtrack by a verified route to the nearest untested connector instead of continuing local tile-by-tile wandering. After every floor transition, re-read state and map data, update the floor graph, and reassess the objective. Do not repeat failed movement, revisit exhausted pockets, or assume that a warp leads onward based only on a marker. Do not use run_skill for behavioral-only skills; read them with process_skill and follow them manually only if relevant.
