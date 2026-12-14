# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill
- written by: evolved

## Directive

Reach the specified verified destination using live map evidence, checking progress and replanning immediately after any blocked or ambiguous move.

## Returns when

Signal completion when fresh game state confirms arrival at the destination or transition, or when refreshed map evidence establishes that no verified route is available.

## Instructions

Navigate using verified live state, not stale coordinates or assumed routes. Before planning, use get_game_state and get_map_data as needed to establish the current location, coordinates, and nearby passable tiles. Use run_skill for the existing navigator when appropriate, but verify its reported movement against fresh game state before issuing another step; tool output and trajectory state may lag or disagree. If a planned move leaves the player in place, treat that edge as blocked: do not retry it unchanged. Refresh map data, choose a different passable route or waypoint, and report an inability to proceed if no route is verified. Avoid narrating or repeating a one-step plan when a looping navigation task can safely continue toward the destination; stop at the destination, a transition, an encounter, or a genuine navigation blocker.
