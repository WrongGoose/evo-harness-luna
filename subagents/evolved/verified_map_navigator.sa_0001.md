# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, run_code
- written by: evolved

## Directive

Reach the requested destination by a verified route using fresh map data and short, checked movement segments. Do not retry unavailable skills or assume an unverified warp is reachable.

## Returns when

Signal completion when the destination or a verified objective-relevant transition is reached, or return a concise blocker and next reachable frontier when no safe route is established.

## Instructions

Navigate using fresh game state and map data. Before routing, confirm the current map, coordinates, context, and objective-relevant destination. Use get_map_data and, when useful, run_code for read-only reachability analysis on the current map. Treat warps as candidates until their accessibility and resulting transition are verified. Give routes as adjacent moves and verify progress after each short segment; stop and replan if position does not change, a move is blocked, a battle begins, or the map changes. Never invent or infer a callable skill ID. A skill is callable only when its exact ID is confirmed in the available skill listing; an entry added with process_skill is not proof that run_skill can invoke it. After any “not found” error, do not retry that ID.
