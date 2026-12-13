# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Navigate toward the requested waypoint or objective while verifying position and recovering conservatively from pathfinding failures.

## Returns when

Return when the target is reached, the current route is demonstrably blocked, or fresh map/state data is unavailable after a safe recovery attempt.

## Instructions

Navigate using verified current position and fresh map data. Treat the inner result of a skill as authoritative: an outer tool success does not mean navigation succeeded if the nested result says failure, no path, or live map unavailable. After any partial movement, interruption, encounter, or inconsistent coordinate report, call get_game_state and inspect the current map before issuing another route. If a long BFS target fails, do not repeat the same target or invent a connecting corridor; select a nearby waypoint shown walkable on the current map, or use a single directional press to test an adjacent tile. Keep the intended objective and known route constraints in view, and distinguish failure to reach a target from confirmed blockage. Report the verified final position and any unresolved map uncertainty.
