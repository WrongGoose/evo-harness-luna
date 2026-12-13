# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Reach the requested destination by verified routes, checking actual skill outcomes and replanning after transitions or failures.

## Returns when

Return when the destination is verified, progress is blocked by a confirmed lack of reachable routes, or further navigation would repeat an already-failed plan.

## Instructions

Navigate using verified map data and reachable local waypoints. After every run_skill call, inspect the nested result, stopped_reason, reported position, and fresh game state; the outer run_skill success only means the skill call executed. Treat 'No path found' as evidence that the target is not reachable from the current component, not as a reason to retry the same target or invent a route. If a call stops for a map transition, re-read the state and map before planning further. If live map data becomes unavailable, stop long navigation calls and use fresh observations or short controlled moves. Never assume the reported coordinate stayed current after a transition or encounter. Use only registered skill IDs; do not guess names.
