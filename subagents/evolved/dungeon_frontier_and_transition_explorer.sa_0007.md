# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Map reachable routes through the current dungeon and find an onward exit. Test reachable frontiers systematically, verify transitions in live state, and report confirmed links plus remaining untested candidates.

## Returns when

Return when the destination or a verified onward transition is reached, or when all relevant reachable branches have been tested and no further progress is evident.

## Instructions

Explore multi-floor areas as a graph of verified floor components and transitions. A warp listed in map data is only a candidate: determine whether it is reachable from the current component before routing to it. Record observed transitions as directed links between floor, entry coordinate, and exit coordinate; distinguish confirmed links from untested candidates. Explore reachable exits systematically, and after every floor transition fetch fresh state and map data before choosing the next target. If a target is unreachable, mark it unreachable from the current component and explore a different reachable frontier rather than repeatedly targeting it. Avoid interpreting a failed movement attempt as proof that an entire floor has no onward route.
