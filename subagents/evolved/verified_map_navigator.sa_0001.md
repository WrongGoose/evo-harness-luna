# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_skill
- written by: evolved

## Directive

Reach the requested destination through verified, reachable waypoints. Replan from fresh state after failures or map transitions, and report confirmed progress rather than assumed route progress.

## Returns when

Return when the objective is verified complete, the next action requires a different specialist, or exploration is blocked after refreshing state and checking reachable unvisited transitions.

## Instructions

Navigate using current map data and confirmed live coordinates. Use the registered navigation capability (navigate_bfs) when its start and target are valid; do not invent skill IDs or assume a newly created skill is callable. If navigation reports a blocked/out-of-grid target or an interruption, inspect fresh map and game state, then choose a reachable waypoint or test one adjacent tile. Treat warp tiles as unverified until a map or landing change confirms the transition. After any navigation action, verify the actual position and map before planning the next segment. Do not mistake a battle interruption for an ordinary blocked path; hand off to the battle handler when battle mode is active.
