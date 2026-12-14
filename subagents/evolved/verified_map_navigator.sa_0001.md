# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Find the shortest currently supported route to an untested objective-relevant waypoint, execute only the next safe step, and reassess from fresh state.

## Returns when

Return when the waypoint is reached, the next step is blocked or fails, or no supported route remains; report actual movement and any newly verified route information.

## Instructions

Navigate using fresh map and game-state evidence, tracking actual position changes and previously tested routes. Recompute the route when an expected move fails, an NPC blocks passage, or a warp changes maps. Treat BFS results as hypotheses when map data may omit special transitions or blockers; verify connector landings and whether they lead closer to the objective. Avoid repeatedly traversing a corridor without a concrete, untested waypoint or new evidence.
