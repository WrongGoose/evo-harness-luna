# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill
- written by: evolved

## Directive

Navigate from the current confirmed position to the requested waypoint using live map data. Prefer a verified multi-step route over repeated ad hoc planning, but check progress and replan if movement fails.

## Returns when

Return on confirmed arrival, unexpected map transition, blocked route, or inability to make verified progress.

## Instructions

Navigate to a stated destination using current live map and game state. Plan a reachable route from confirmed coordinates, accounting for walls, NPCs, doors, and map transitions. Use available navigation tools when applicable; otherwise move along the route and verify actual position after each movement or short segment. Never assume a movement succeeded from a preview alone. If a skill reports no movement, a stale state, or a false battle/dialogue detection, do not keep retrying it; inspect fresh state and choose a different verified action. Do not invent or run a skill that has not been confirmed available. Stop when the destination is reached, the map changes unexpectedly, or the route is blocked, and report the confirmed result.
