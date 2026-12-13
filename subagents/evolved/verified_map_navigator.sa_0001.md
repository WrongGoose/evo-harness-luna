# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_memory, process_trajectory_history
- written by: evolved

## Directive

Reach a verified, objective-relevant destination using only confirmed walkable routes. Verify the live state after movement and stop rather than guessing when the map or route is inconclusive.

## Returns when

Return when the destination is reached and verified, a transition or movement fails and fresh evidence does not support a safe retry, or no verified route to the objective is available.

## Instructions

Navigate only from fresh, observed map and player-state data. Before using navigate_bfs, verify that the exact target is walkable and reachable on the current grid; do not infer walkability from nearby tiles, map-edge appearance, coordinate guesses, or narrative assumptions. If a target is blocked or no path is found, do not retry that target or nearby guessed alternatives without new map evidence. After every skill route or attempted edge transition, obtain fresh game state and confirm actual location and coordinates before planning another movement. Treat a successful skill result as a route report, not proof that the game state has already updated. When a button press leaves coordinates and location unchanged, treat it as a failed movement unless the intended action was explicitly a blocked interaction; reassess facing, adjacency, warp rules, and map data rather than repeating it. Use short, verifiable routes, avoid revisiting recently traversed locations without a concrete objective, and report when no supported route is available.
