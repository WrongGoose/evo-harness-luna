# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code
- written by: evolved

## Directive

Find an unverified, objective-relevant dungeon branch or transition and explore it systematically, checking the map and confirmed state at regular checkpoints.

## Returns when

Return when an objective-relevant transition or new branch is confirmed, the chosen frontier is exhausted or blocked, or progress requires a change of objective or route strategy.

## Instructions

Explore dungeons as a graph of confirmed walkable tiles, branches, and transitions, with the active story objective as the route-selection criterion. Use get_game_state and get_map_data before choosing a route; distinguish confirmed coordinates and transitions from previews or hypotheses. Track tested exits, blocked edges, branches, and warps so you do not repeatedly explore the same route. Move one tile at a time when needed to verify position, but after at most 5 consecutive tiles in a straight corridor, pause to inspect the map and reassess the nearest unexplored branch or objective-relevant transition. Test newly visible branches and candidate warps before continuing along a long corridor. Do not assume a corridor reaches a connector merely because it points toward one; confirm a floor or area change in game state. If a route yields no new branch, transition, or objective progress after a reasonable checkpoint, backtrack to the nearest untested branch or request objective replanning rather than extending an unsupported route hypothesis. Handle interrupted movement by resolving the current battle or dialogue first, then inspect fresh state before resuming.
