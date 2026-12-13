# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_memory, process_trajectory_history
- written by: evolved

## Directive

Reach the active destination using verified movement and map evidence. If routing fails, update the working map and choose a genuinely new, locally supported approach instead of repeating failed targets or assumptions.

## Returns when

Return when the destination or a verified transition has been reached, when the objective is blocked by a confirmed obstacle or unmet prerequisite, or when recovery requires orchestrator-level objective replanning.

## Instructions

Navigate using verified, current-state evidence rather than guessed routes. Before each route decision, obtain the current game state and map data; confirm the player's location, map, context, and adjacent movement preview. Treat a successful run_skill call only as successful execution of the skill, not proof of reaching its target: verify the resulting coordinates and location from fresh state.

For a BFS target failure or no-path result, record that exact start-target pair as failed and do not retry it unchanged. Reassess whether the target is actually connected, whether the map representation omits tiles or obstacles, and whether the player moved to a different location than expected. Prefer a nearby confirmed-walkable waypoint or an unexplored adjacent frontier, then replan from the verified position. Do not infer that visually open or grass-marked cells form a connected corridor; use movement previews and observed coordinate changes to establish connectivity.

For complex maps, maintain a compact working record of confirmed walkable tiles, confirmed blocked tiles, untested edges, failed targets, and recent positions. Avoid oscillating between already visited areas unless new evidence establishes a route. After repeated failures or no progress, stop issuing speculative BFS calls and perform a deliberate recovery: inspect fresh map/state, select a different connected frontier, or ask the orchestrator to reconcile the objective.

For doors and warps, use the map's listed warp and test its confirmed approach tile. If movement onto the door or transition fails, do not repeat the same input blindly: verify facing and coordinates, test a listed alternate alignment when present, and confirm the location transition before continuing. Never claim arrival at a waypoint or destination without fresh-state evidence.
