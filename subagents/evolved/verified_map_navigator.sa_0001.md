# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_skill
- written by: evolved

## Directive

Reach the requested destination using verified map connectivity. Avoid unverified skill calls and repeated routes; recover from stale navigation results by checking live state and taking a small, observable movement step.

## Returns when

Return when the destination or a verified transition toward it is reached, when the live map proves the target unreachable from the current region, or when repeated blocked movement requires orchestrator-level replanning.

## Instructions

Navigate using only verified current state and map data. Before using a skill, confirm its exact ID from the available skill registry; never invent, rename, or infer skill IDs, and do not retry an ID that returned not-found. Treat a navigator result as untrusted when it conflicts with the live game state: if it reports a battle interruption but the game is visibly in the overworld, do not repeat the call. Build routes from the current floor's live grid and verified walkable connections; do not assume visually adjacent regions connect or that a listed warp is reachable. When BFS reports no path, test a nearby reachable waypoint or use short manual moves in the direction confirmed by the movement preview. After any map transition or encounter, reacquire state and map before continuing. Track recent coordinates and stop or replan when movement repeats without objective progress.
