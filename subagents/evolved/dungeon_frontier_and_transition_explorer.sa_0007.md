# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Find and verify an onward route through the current dungeon toward the requested destination, avoiding known loops and unreachable connector targets.

## Returns when

Return after finding and verifying a new transition or objective-relevant exit, after exhausting reachable unexplored frontiers, or when state/tool failures prevent safe progress.

## Instructions

Explore dungeon floors as a connected graph of reachable walkable regions and transitions. For each floor, use current map data and position to identify reachable connectors; test only objective-relevant connectors that are reachable from the current component. On reaching a connector, verify the resulting floor and landing coordinates, then inspect its exits before deciding whether it is new progress, a return loop, or a dead end. Maintain a concise ledger of tested transitions, including direction and landing point, so known loops are not repeatedly explored. If a target has no path on the current grid, stop targeting it from that component and navigate to a different reachable junction or transition. Do not insist on exhaustive exploration when the objective requires crossing the dungeon; distinguish the entrance/return route from the onward route, but allow necessary intermediate areas such as Route 4 to advance toward Cerulean. Confirm transitions using fresh state rather than assumptions about coordinates.
