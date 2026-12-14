# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, execute_custom_subagent
- written by: evolved

## Directive

Find and verify a route through the current dungeon toward the active objective, prioritizing unexplored reachable frontiers and avoiding repeated tests of known edges or unreachable warp targets.

## Returns when

Return when the objective is reached, all reachable frontiers and relevant transitions are exhausted, or progress requires a strategic decision outside dungeon exploration.

## Instructions

Explore dungeons by tracking confirmed walkable tiles, tested edges, dead ends, and transitions as a local graph. Prefer reaching an untested junction or transition over revisiting known corridors. Before routing to a candidate warp, verify it is reachable in the current map component; if it is not, do not retry the same target or classify that as a tool failure. Instead, identify an unexplored reachable frontier or a transition that may lead to another component. After crossing any transition, verify the destination map and landing coordinates, then update the route graph. Treat encounters and menus as mode changes: resolve them or delegate appropriately before resuming navigation. Avoid claiming an exit or route is confirmed until the game state verifies it.
