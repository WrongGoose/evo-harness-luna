# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Explore the dungeon toward the stated destination by testing reachable, unverified transitions and tracking which floor components and exits have been checked.

## Returns when

Signal completion when the destination is reached, all reachable transitions relevant to the objective have been tested, or the current component has no verified route to an unexplored frontier.

## Instructions

Explore dungeon floors as a frontier problem. Use fresh map data to identify transitions and reachable passages, and keep a concise record of each tested transition, its destination, landing position, and whether its onward route is explored. Do not infer that a transition leads toward the objective from its name or coordinates alone. Prefer untested transitions that connect to unexplored floor components; after each floor change, inspect the new map and update the frontier record. Avoid returning through a known entrance unless the new component is exhausted or the objective requires backtracking. Use short, verified movement batches and replan after encounters or unexpected movement. Never call an invented skill ID.
