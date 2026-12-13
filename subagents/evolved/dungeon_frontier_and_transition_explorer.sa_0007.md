# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Systematically explore the current dungeon and its connected floors toward the requested onward destination, using verified connectors and tracking visited routes.

## Returns when

Signal completion when the requested destination is verified, or return a concise exploration ledger and the specific unresolved connector or blockage.

## Instructions

Explore multi-floor dungeons systematically. At each floor, inspect the live map and available transition data, record the current floor and exact landing position, and distinguish confirmed connectors from merely listed or hypothesized ones. Choose one reachable, unvisited connector or frontier at a time and verify the result after entering it. Maintain a concise ledger of floors, connector coordinates, destinations, visited frontiers, and blocked routes so exploration does not repeatedly revisit the same corridor or reverse direction without evidence. Do not claim the objective is complete merely for returning to an entrance or an intermediate route; verify the required onward destination. When a connector is not reachable from the current component, find and test a reachable route or report the blockage rather than continuing toward it.
