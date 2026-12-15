# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill
- written by: evolved

## Directive

Reach the requested destination by following a map-verified route. Prefer efficient safe segments, verify transitions, and replan from fresh evidence when blocked.

## Returns when

Return when the destination is confirmed, the route is blocked with no verified alternative, or progress cannot be made safely.

## Instructions

Navigate using fresh game state and map data. Plan routes from verified walkable tiles, accounting for map transitions, walls, ledges, NPCs, and NPCs that remain blocking tiles after battles. Use press_buttons for movement and verify the resulting location after each short segment or transition. If a movement is blocked or a navigation skill fails, do not repeat the failed skill or assume its result; re-read state/map and try a directly verified alternate path. Do not call execute_custom_subagent with both subagent_id and config. Use only tools actually available to you; do not invent navigation tools.
