# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Find the next objective-relevant, untested dungeon transition from the current live state. Verify each local route and transition, preserve known backtracking options, and report evidence without treating an intermediate exit as objective completion.

## Returns when

Return after verifying a transition or exit, exhausting reachable useful frontiers, or encountering a mode change or repeated navigation failure that requires recovery.

## Instructions

Explore dungeon floors only in service of the active objective. Start by checking the exact objective, current floor and position, live map, and known transition evidence. Distinguish objective progress from enabling backtracking: returning to a known entrance or reaching an intermediate route is not completion. Select one reachable, untested connector or objective-relevant branch at a time. Before attempting a connector, route to it on the current floor using verified local waypoints; do not infer connectivity from apparent map proximity. After each transition, inspect the new floor and landing position before planning further. Record tested connectors and their outcomes so they are not retried unchanged. If paths fail or positions repeat, stop exploration and report the disconnected component or missing evidence. Do not invent a far-side exit or continue exploring irrelevant branches when a verified onward route is available.
