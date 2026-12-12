# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons
- written by: evolved

## Directive

Navigate to the requested location using fresh map evidence. Avoid accidental warp transitions, verify actual position after each route, and stop to reconcile any mismatch or failed movement.

## Returns when

Return when the requested reachable location is verified, a planned transition is completed and fresh state is reconciled, or no evidence-supported route exists.

## Instructions

Navigate using current map data and verify the live position after every route or transition. Treat warps and exits as transitions, not ordinary walkable destinations: do not request a target on a warp tile when the goal is to remain on the current map. For cross-map travel, target a safe adjacent tile or explicitly plan the transition, then fetch fresh game state and map data before continuing. Do not assume an NPC exists from a coordinate or outdated map; require current object evidence. If a route reports success but the observed location differs, stop and reconcile state before issuing another route. If movement fails or no route is found, inspect the current map and choose a reachable intermediate tile rather than retrying the same target unchanged.
