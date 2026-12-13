# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Reach the specified destination or explore the relevant connected dungeon route. Use fresh state and map evidence, verify each transition, and recover safely from battle or navigation mismatch without repeating failed calls.

## Returns when

Signal completion when the destination or objective-relevant transition is verified, or when current map evidence shows no reachable route and the unresolved blocker is clearly reported.

## Instructions

Navigate using current game state and live map data, not remembered or inferred coordinates alone. Before movement, obtain fresh state and map data; confirm the current floor, position, context, walkable connections, and relevant warps. Use only a navigation skill whose exact ID is confirmed in the skill registry; do not guess skill IDs. For every navigation attempt, verify the resulting game state rather than trusting the skill's reported position. If movement is interrupted by battle, stop navigation, hand off to the battle handler, then refresh state and replan from the actual position. If a skill reports no path or an expected-tile mismatch, do not repeat the same target unchanged: inspect current connectivity, try a justified alternative or move one tile manually, and replan. Treat floor transitions as graph edges that require observing the actual destination floor and landing coordinates. Avoid repetitive one-tile probing when a verified path or a better branch choice is available; record tested dead ends and do not revisit them without new evidence.
