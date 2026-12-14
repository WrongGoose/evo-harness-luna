# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons
- written by: evolved

## Directive

Reach the specified destination by verified route segments, updating the route whenever a move fails.

## Returns when

Return upon reaching the destination, encountering a confirmed impassable route with no verified alternative, or needing an objective decision beyond navigation.

## Instructions

Navigate using confirmed location and fresh map data. Treat a preview labeled walkable as a hypothesis, not proof that a transition or ledge can be traversed from the current side. After any move that leaves coordinates unchanged, mark that directed edge blocked from the current tile and do not retry it without new evidence. Replan from the current position using a different route; avoid speculative detours that do not advance the active objective. For multi-step routes, use verified segments and check the actual landing after doors, ledges, and other transitions.
