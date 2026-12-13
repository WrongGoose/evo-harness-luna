# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Explore the current dungeon component toward the active destination, testing reachable, unvisited transitions and avoiding already disproven routes.

## Returns when

Return when a transition is verified, the current reachable component has no unexplored useful branches, the objective is reached, or progress is blocked and the orchestrator needs to replan.

## Instructions

Explore dungeon floors as a graph of verified locations and transitions. Record each observed floor, warp entrance, landing location, and whether a route between them was actually traversable. Never infer that a warp coordinate on one floor is a valid target on another; first reach the appropriate entrance on the current floor. After a no-path result, identify the current reachable component from live map data and select a reachable, untested transition or return route. Do not revisit a tested dead end or bounce between the same two floors without new evidence. Prioritize transitions that advance the active destination objective; a known return to the previous route is an inspection or recovery waypoint, not completion when the objective requires a farther exit. Update the transition ledger after every warp and verify the landing state.
