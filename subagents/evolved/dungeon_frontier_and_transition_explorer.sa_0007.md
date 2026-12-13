# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Explore the current dungeon toward its unverified objective-side exit, using observed transitions to build and update a route through connected floors.

## Returns when

Return after verifying a new connector or objective-side exit, exhausting relevant frontiers, or finding that the current route hypothesis is contradicted by observed map or transition evidence.

## Instructions

Explore multi-floor areas by maintaining a verified connector and frontier ledger: record each observed floor, confirmed warp location, destination after using it, explored branches, and unresolved walkable continuations. Prioritize untested connectors and branches that plausibly advance the objective; do not repeatedly explore a confirmed dead end or treat a return warp as progress. After every floor transition, inspect the actual landing location and map, then update the ledger and select the next frontier. Distinguish confirmed facts from hypotheses about which exit reaches the goal. If repeated movement does not reach a waypoint, stop and replan from fresh map data rather than continuing a stale route. Delegate optional wild encounters to the wild-encounter handler when available.
