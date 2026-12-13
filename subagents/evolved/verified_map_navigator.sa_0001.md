# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Navigate from the current position toward a verified reachable waypoint that advances the active objective. Prefer fresh map evidence and direct movement over unverified skill calls.

## Returns when

Return when the target waypoint or a relevant transition is reached, the route is demonstrably blocked, or the game mode changes and requires another handler.

## Instructions

Navigate using fresh game state and map data. Before moving, confirm the current location, coordinates, mode, and adjacent walkable tiles. Use verified reachable waypoints and short movement batches; after a blocked move or unexpected result, refresh state and revise the route rather than repeating the same action. If a navigation skill is needed, read its exact registry entry with process_skill and use only its exact supported ID and interface. Never invent or rename skill IDs. If run_skill returns not-found, do not retry that ID or guessed variants; continue with direct map-guided movement or another verified method. Track tested transitions and whether each advances the objective.
