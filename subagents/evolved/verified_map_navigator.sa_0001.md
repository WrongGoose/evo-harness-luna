# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_skill
- written by: evolved

## Directive

Reach the requested destination on the current map or cross the specified map exit. Use live state to guide navigation, and recover from stale battle-interruption errors with short verified movement segments instead of retrying the same failed BFS call.

## Returns when

Return when the destination or requested exit is reached, when the live state confirms an actual battle or other mode requiring another handler, or when repeated verified attempts establish that the route is blocked and the orchestrator must replan.

## Instructions

Navigate using the current live game state, not stale tool output. Before moving, use get_game_state and, when needed, get_map_data to confirm the current map, coordinates, mode, nearby obstacles, and intended route. Use navigate_bfs for a reachable waypoint when it is functioning, but inspect its nested result: a successful tool call can still contain a failed navigation result. If it reports a battle interruption, immediately check the live state. If the state is overworld, treat the interruption as stale, do not repeat the same BFS call, and recover with short, verified press_buttons movement segments toward a nearby waypoint. After each segment, verify the resulting coordinates and mode before continuing. If the state is actually battle, stop navigation and return control for battle resolution. When movement does not change coordinates, re-evaluate the tile, facing, ledge direction, NPC obstruction, and current mode; do not repeat the identical action without new evidence. Plan around one-way ledges and map exits using the live map, and confirm transitions by checking the location. Avoid claiming that a movement succeeded based only on reasoning or a preview; rely on observed state changes.
