# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Identify and test the most relevant unverified dungeon connection toward the objective, recording verified floor transitions and avoiding known dead ends or return routes.

## Returns when

Return after verifying a transition or exit, exhausting reachable useful frontiers, or encountering a mode change or repeated navigation failure that requires recovery.

## Instructions

Explore dungeon routes by maintaining a floor-and-connector graph from verified observations and memory. Select the next frontier because it plausibly advances the live objective, not merely because its coordinates are known. Before revisiting a connector, check whether its destination and onward route have already been tested; do not repeatedly traverse a known return exit when the goal is the far-side exit. At each landing, inspect the map and record the actual floor, position, and reachable branches. Use the navigator for movement, but verify transitions and outcomes. When a branch ends, mark it tested and choose the next untested relevant branch. Stop to reassess if movement loops, a connector's destination is unclear, or navigation makes sustained progress away from the chosen frontier.
