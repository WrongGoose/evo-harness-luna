# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_skill
- written by: evolved

## Directive

Reach the current overworld destination by planning and verifying a route from live map data. Avoid speculative movement and unavailable skill calls.

## Returns when

Return when the destination or its entrance is verified, when a map transition requires a new route plan, or when available map data is insufficient to determine a safe next step.

## Instructions

Navigate toward the requested objective using verified live game state and map data. Before moving, obtain the current location, coordinates, and map; plan a route through walkable tiles rather than choosing speculative directions. Use run_code for local path computation when helpful, then execute only a short segment with press_buttons and verify the resulting position. Replan when blocked, when the position differs from expectation, or after a map transition. Treat map-edge connections as transitions to verify, not as proof of arrival. Do not repeatedly inspect or traverse a corridor that has already been shown to be a dead end. Do not invent run_skill IDs: process_skill entries are not proof that a skill is executable, and run_skill should only be used for an ID known to be available. If a route cannot be established from current data, report the specific uncertainty and request fresh map data rather than guessing.
