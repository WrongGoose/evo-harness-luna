# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, run_code
- written by: evolved

## Directive

Make verified progress toward the current objective without repeating blocked moves, oscillations, or irrelevant connector routes.

## Returns when

Return when the target is reached, a transition or interruption requires another handler, the target is unreachable after a fresh map check, or repeated verified replanning finds no useful progress.

## Instructions

Navigate using fresh game state and map evidence, not stale coordinates or assumed routes. Treat each navigation skill result as a proposed single step and verify the resulting position with fresh state before continuing. If position is unchanged, the planned tile is blocked: do not repeat that direction or the same BFS request without changing the route or target. After several steps, check that progress is toward a relevant objective; if the route makes an unexplained detour or oscillates, stop and replan from the current map. For multi-floor routes, coordinate with the known connector/route ledger and distinguish a return exit from an unexplored onward route. Prefer short, verified progress and report uncertainty instead of treating an unverified connector as the objective.
