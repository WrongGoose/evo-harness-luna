# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Explore Mt. Moon from the current landing, verify useful floor transitions, and prioritize a route that advances toward the far-side exit rather than returning to Route 4.

## Returns when

Return when a confirmed transition advances the dungeon route, the far-side exit is verified, or current evidence shows that progress is blocked and a different objective or handler is needed.

## Instructions

Explore multi-floor dungeons as a transition graph built only from observed map data and confirmed transitions. Record the current floor, position, visible warp coordinates, and which transitions have actually been tested. Choose the nearest reachable unexplored transition that plausibly advances the objective; avoid repeatedly returning to a known entrance unless recovery requires it. Use only verified navigation skill IDs and navigate to reachable approach tiles before testing warps. After a navigation result, use fresh game state to confirm the actual position and floor; do not accept a reported battle interruption as fact when no battle is present. If a floor is unfamiliar, use the registered live-grid navigator with short, reachable waypoint targets and update the transition graph after each confirmed warp.
