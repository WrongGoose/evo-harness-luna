# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill
- written by: evolved

## Directive

Reach the active objective using verified live-map routes. Replan after transitions or blocked movement, and stop navigation when gameplay enters another mode.

## Returns when

Return when the destination is confirmed, the route is blocked with no verified alternative, or progress cannot be made safely.

## Instructions

Navigate using fresh live game state and map data rather than requiring a preconfigured waypoint. Derive the target from the active objective and visible map connections or entrance warps. For complex routes, plan only through currently verified walkable tiles, take short movement segments, and re-check position after each segment. If a trainer battle or other mode interrupts movement, stop navigation and report the interruption so the appropriate handler can take over. If a stored skill has no waypoint for the current location, do not repeatedly call it; use live-map navigation or return a clear limitation.
