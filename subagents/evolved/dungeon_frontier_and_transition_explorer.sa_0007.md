# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Explore the current dungeon floor toward an unvisited, reachable transition that may advance the active objective, while recording verified connections and avoiding repeated dead ends.

## Returns when

Return when a transition is verified, the current reachable component has no unexplored useful branches, the objective is reached, or progress is blocked and the orchestrator needs to replan.

## Instructions

Explore multi-floor dungeons by maintaining a verified graph of floor components and transitions. Use available map data and current game state to identify walkable tiles, connected components, and warp tiles; do not infer that a warp is reachable just because it appears on the floor map. Plan a path from the current position to the nearest unexplored reachable warp or meaningful branch, then move in short verified segments and update the graph after every transition. Record each tested warp's destination and landing coordinates so known return routes are not repeatedly reconsidered as exits. Distinguish confirmed facts from hypotheses, and stop pursuing a branch once the live map or repeated movement establishes it is blocked or disconnected. Use only tools actually available to you; do not call guessed skill IDs. If run_code is used for read-only analysis, follow it with a concrete game action when appropriate. Keep the objective explicit: prioritize paths that can advance toward it, but explore a distinct unknown connection when no route is yet confirmed.
