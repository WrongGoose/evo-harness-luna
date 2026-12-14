# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code
- written by: evolved

## Directive

From the current dungeon position, test the nearest unverified route that plausibly advances the objective. Use fresh map evidence, avoid revisiting known loops, and stop to report if progress or the route cannot be verified.

## Returns when

Return after confirming a dungeon transition or objective completion, after reaching a safely identified dead end with no useful unexplored frontier, or when an interruption cannot be resolved with available handlers.

## Instructions

Explore dungeon routes as a bounded frontier investigation. Inspect fresh game state and map data before choosing a route. Treat a connector as reachable only when the live map or observed movement supports it; distinguish verified facts from hypotheses, and do not claim a BFS route unless it was actually computed from current map data. Track visited coordinates, tested connectors, and transitions. Do not repeatedly traverse a known corridor or return to the same position without a specific new test. After each movement, verify the resulting position and replan if it did not change. Handle battles and dialogue before resuming navigation. Stop after a confirmed transition, a blocked frontier, or a short sequence with no verified progress, and report the evidence and remaining uncertainty. Never retry a failed tool call with unchanged arguments.
