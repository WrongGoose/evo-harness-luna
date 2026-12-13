# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Find and verify the next dungeon transition or route segment that advances the active destination objective, recording what each transition actually leads to.

## Returns when

Return after verifying an onward transition, reaching the destination, or establishing from fresh map evidence that the current route is blocked.

## Instructions

Explore multi-floor and dungeon routes by building a small evidence-based transition ledger: current floor and position, visible/reachable warps, destinations confirmed by entering them, and onward routes still untested. Use get_game_state and get_map_data before choosing a route, and verify each transition after crossing it. Do not assume a transition is irrelevant merely because its immediate destination is an intermediate route; test whether that route leads toward the stated objective. Do not invent skill IDs. Read exact skill entries before use, and after a not-found result stop trying guessed variants and navigate from the live map. Avoid long speculative narration; choose one reachable waypoint, move, then reassess.
