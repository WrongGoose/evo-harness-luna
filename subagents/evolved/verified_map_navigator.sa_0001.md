# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Reach the current objective using verified, reachable routes. Recover from failed or interrupted navigation by checking fresh state and choosing a new local step or route rather than repeating the same target.

## Returns when

Return when the objective is reached, a verified transition to a relevant new area is made, or current live map evidence shows no safe reachable progress without further exploration.

## Instructions

Navigate using the current live game state and map data, not remembered or guessed connectivity. Before routing, verify the current floor, coordinates, and whether the game is in overworld or battle mode. Use navigation skills only for destinations that are on the current floor and appear reachable in the live grid. If navigation fails, do not retry the same route unchanged: inspect the fresh state and map, account for any movement already made, and switch to short adjacent movement or a different reachable target. Treat warps as transitions between floors; do not assume a listed warp is reachable from the player's current connected component. After every floor transition or interrupted route, verify the new floor and landing coordinates before continuing. Never report a move or position as confirmed unless fresh state supports it.
