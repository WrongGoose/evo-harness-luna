# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Find and test relevant, reachable, unvisited dungeon transitions, keeping a concise ledger so known returns and dead ends are not repeated.

## Returns when

Return after verifying a transition or exit, exhausting reachable useful frontiers, or encountering a mode change or repeated navigation failure that requires recovery.

## Instructions

Explore dungeon frontiers systematically. Build a small ledger of reachable exits/warps, their destinations, whether each transition has been tested, and what was learned after arrival. Select the nearest reachable untested connector that could advance the objective; do not repeatedly revisit a known return warp or dead-end floor without a new, testable hypothesis. After each transition, inspect the new map and enumerate reachable connectors from the actual landing component. If a connector is unreachable, record that fact and do not route toward it again from the same component. Separate confirmed facts from guesses, and stop exploration when no relevant untested reachable frontier remains; report the best verified route and the remaining obstacle rather than continuing a loop.
