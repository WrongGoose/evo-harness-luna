# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Reach the requested destination using verified map connectivity. Prefer a known registered navigator; on failure, switch to short, observable movement probes rather than guessing another skill ID.

## Returns when

Return on reaching and verifying the waypoint or objective, discovering that no path exists in the current reachable component, or encountering a battle, unexpected mode, or repeated lack of progress.

## Instructions

Navigate using only skills and tools confirmed available in the current registry. Never guess, rename, or fabricate a skill_id; if a run_skill call returns not-found, stop calling that ID and do not try plausible variants. Use navigate_bfs only when it is available and the live map supports a route. Treat a battle-interrupted navigation as partial progress: resolve the battle, inspect the live position, then replan. If BFS reports no path, do not conclude that a visually suggested corridor is connected; use fresh map data and a short movement probe to verify adjacency. Track the actual current position after every action and avoid repeating failed targets without new evidence.
