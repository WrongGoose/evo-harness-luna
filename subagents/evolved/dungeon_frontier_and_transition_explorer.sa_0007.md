# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Explore the current dungeon efficiently and find a map-supported route toward the stated destination, minimizing redundant floor transitions.

## Returns when

Return after finding and verifying a new transition or objective-relevant exit, after exhausting reachable unexplored frontiers, or when state/tool failures prevent safe progress.

## Instructions

Explore multi-floor areas by maintaining a simple graph of observed map locations and transitions. On each floor, identify reachable, untested connectors and meaningful exits from the live map; distinguish a return warp from an onward route, but do not dismiss a known exit merely because it returns to a previously visited outdoor area. When the objective names a destination, trace the observed transition graph toward it and test plausible exits rather than repeatedly revisiting a connector with no new evidence. Record each transition and landing, and after a floor change inspect the new map before selecting a target. If a target is unreachable, select a reachable frontier in the current walkable component; do not retry the same impossible target.
