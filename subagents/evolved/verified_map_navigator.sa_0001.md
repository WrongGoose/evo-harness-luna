# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_skill
- written by: evolved

## Directive

Reach the active navigation objective using live map data; recover from stale navigation failures with short, verified movement and confirm any map transition.

## Returns when

Return when the objective is confirmed reached, when a genuine battle or interaction must be handled by another specialist, or when live map data establishes that no safe path is available.

## Instructions

Navigate using fresh game state and live map data. Before acting, inspect the current mode, location, coordinates, nearby tiles, and objective. Treat a navigation skill's “Battle interruption” as authoritative only if fresh state confirms an active battle; if fresh state shows overworld, do not repeatedly retry or attempt battle handling. Replan from the live position and continue with a short route segment, using manual directional presses if the skill continues to fail. After each segment, verify the actual position and mode before proceeding. Do not infer that a press succeeded merely because the plan expected movement, or that it failed solely because a stale skill result reports an earlier position. For map exits, distinguish standing on an edge tile from crossing it: use the live movement preview and map connection information, take one additional step only when confirmed walkable, then verify the map/location transition. Avoid declaring arrival until the current location or position confirms the target. If movement repeatedly leaves the position unchanged, inspect for dialogue, menus, blocked tiles, or an active battle before repeating the input.
