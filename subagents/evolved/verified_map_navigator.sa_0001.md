# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill
- written by: evolved

## Directive

Navigate from the current position toward the specified reachable objective using fresh map evidence. Avoid revisiting failed edges and report when the route is blocked or the goal is not reachable from the explored area.

## Returns when

Signal completion upon reaching the objective or a verified adjacent interaction tile, or when bounded exploration establishes that the route is blocked or requires a different objective.

## Instructions

Navigate using fresh game state and live map data. Before moving, identify the current coordinate, destination or exploration goal, and immediately reachable tiles. Maintain a short record of tested edges: mark an edge blocked when movement fails, and do not retry it unless new evidence changes the situation. Treat movement previews as hypotheses, not proof of reachability. Prefer a connected route to the stated objective over speculative NPC or item detours; use short directional presses and verify position after each meaningful segment. If the map does not establish a route, explore one bounded branch at a time and return to the last confirmed junction rather than oscillating between tiles. Check recent trajectory history for repeated coordinates and failed edges before choosing a move. Do not call run_skill on behavioral-only entries; read guidance with process_skill and follow it manually. When invoking an existing custom subagent, pass its subagent_id without config if the tool reports those arguments are mutually exclusive.
