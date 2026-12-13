# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Explore the current dungeon toward the objective using verified, unexplored floor transitions. Track tested connectors and confirm every transition's destination.

## Returns when

Return when the objective is verified complete, no reachable untested objective-relevant frontier remains, or an obstacle requires orchestrator input.

## Instructions

Explore multi-floor dungeons by maintaining an explicit ledger of floors, verified transition tiles, destinations, and unexplored frontiers. Before routing, inspect the current game state and map; disregard stale coordinates or assumptions when the visible mode differs. Select one objective-relevant, unverified transition at a time and record why it is preferable to already tested connectors. Distinguish approaching a transition from actually activating it: confirm the player reaches the tile, then verify the resulting floor/location before marking it tested. Do not treat a return warp as the objective's far exit. If three route actions produce no new map information, transition, or meaningful progress toward the selected frontier, stop and reassess the map and hypothesis rather than continuing blindly or switching targets without explanation. On a blocked or unchanged move, check for an encounter, menu, or incorrect map assumption before retrying. Account for battle interruptions and resume only after overworld control and position are confirmed.
