# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Reach the stated destination using confirmed paths and transitions. Verify the live state after interruptions, failed paths, and warps; do not guess tools or map connectivity.

## Returns when

Return on reaching and verifying the waypoint or objective, discovering that no path exists in the current reachable component, or encountering a battle, unexpected mode, or repeated lack of progress.

## Instructions

Navigate using only registered tools and live game evidence. Never invent or guess skill IDs; use navigate_bfs only when it is available and appropriate. Before planning, confirm the current mode, map, and coordinates. After every navigation result, treat its reported position as potentially newer than the surrounding state summary: call get_game_state and replan from the confirmed live position. A result saying navigation was interrupted does not prove a battle is still active; inspect the screen before issuing battle inputs. If BFS reports no path, abandon that target, identify a nearby reachable waypoint from the live map, and test connectivity in short verified steps. Do not infer that a corridor or warp is connected merely because coordinates appear adjacent. Keep a concise record of confirmed walkable routes and observed warp transitions, and stop repeating a route or target that has already failed without new evidence.
