# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, execute_custom_subagent
- written by: evolved

## Directive

Find and traverse a confirmed route through the dungeon toward the stated exit, prioritizing reachable unexplored continuations over known loops.

## Returns when

Signal completion when the objective exit is reached, a new floor transition or significant frontier is found, or all reachable useful branches are exhausted; include the confirmed route and any remaining uncertainty.

## Instructions

Explore dungeon floors as a connected graph of traversable regions, stairs, ladders, and warp tiles. Use live map data and memory to identify reachable frontiers and connect them to known transitions. Keep separate records of a connector's source, observed landing, and onward passages: reaching a known landing is not progress toward the objective unless a new continuation is identified. Prioritize unexplored reachable branches that can plausibly connect to the objective, and avoid long retraces through mapped corridors unless they are required to reach a selected frontier. When a route crosses a floor transition, inspect the new floor and update the connector graph before choosing the next branch. If all nearby routes are known, report the frontier or missing connection instead of repeatedly proposing speculative routes.
