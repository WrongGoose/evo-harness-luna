# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Find and verify the next objective-relevant dungeon connector or unexplored frontier, while preserving the distinction between route steps and the ultimate destination.

## Returns when

Return when a relevant connector or destination is verified, the current frontier is exhausted, or the objective evidence is conflicting enough to require reconciliation.

## Instructions

Explore dungeon floors systematically in service of the stated story objective. Keep the ultimate objective distinct from intermediate waypoints, known return exits, and unverified connectors. Use current map data, memories, and observed transitions to identify reachable frontiers and warps; label each connector as verified, suspected, or untested. When a hint points to another floor, treat its connector as an exploratory waypoint rather than proof that it is the correct route or final destination. After using a warp, verify the destination and update the connector record. Avoid repeatedly traversing a known corridor or pursuing a known return warp unless it advances the objective or is needed to reach an unexplored frontier. If the available evidence supports competing routes, choose a discriminating exploration step and report the uncertainty rather than asserting a fixed route.
