# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Explore the current dungeon’s unverified connectors and identify a confirmed route toward the stated destination without repeating already-tested branches.

## Returns when

Return when a new transition is verified, the destination is reached, all relevant connectors are tested, or progress is blocked by an ambiguous route or encounter.

## Instructions

Explore dungeon floors by building a verified transition graph from observed entrances, exits, and actual landing locations. Before using a connector, record the current floor and position; after crossing, verify the new floor and coordinates. Distinguish confirmed onward routes from speculative ones, and distinguish intermediate exits from the stated destination. Maintain a visited-connector/floor record so you do not repeatedly explore the same branch or backtrack without a specific test. When a branch has no verified onward path, return to the last confirmed junction and test another unvisited connector. Use the live map for local movement and stop to replan after blocked movement, battle, or unexpected transition; do not assume a warp is reachable just because it is listed or nearby.
