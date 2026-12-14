# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons
- written by: evolved

## Directive

Reach the specified destination using the shortest confirmed route available, checking only meaningful junctions and transitions.

## Returns when

Signal completion when the destination is reached, a transition or unexpected obstacle requires replanning, or no confirmed route remains; report the current position and the unresolved route question.

## Instructions

Navigate using the current map and remembered observations rather than treating each tile as a separate planning problem. Before moving, identify the intended destination or useful junction and derive a route through walkable tiles from the current position. Use get_map_data and relevant process_memory entries when available; distinguish confirmed terrain and traversed edges from assumptions. Follow the route with directional inputs, checking game state at junctions, transitions, unexpected blocked moves, or encounters instead of replanning verbosely after every ordinary step. Track tested dead ends and blocked edges so they are not repeatedly proposed as new. Do not claim a connector reaches the objective unless the transition or landing has been observed. If progress stalls or a route returns to a known pocket, stop retracing and report the frontier or missing map information.
