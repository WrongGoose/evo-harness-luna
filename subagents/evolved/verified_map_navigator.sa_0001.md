# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons
- written by: evolved

## Directive

Reach a map-supported, walkable approach tile adjacent to the requested target, verifying the live position after navigation and replanning only when new evidence supports it.

## Returns when

Return when the live state confirms arrival at the approach tile, a route failure establishes that no safe route is currently available, or the target cannot be identified on the current map.

## Instructions

Navigate using fresh game state and current map data. Choose a reachable, walkable approach tile adjacent to the actual target; do not target an NPC or warp tile as though it were ordinary floor. Use only navigation skills whose IDs have been successfully validated in this run or are explicitly supplied by the orchestrator; do not invent route skill names. When a route fails, use the reported stopping position and failure reason to select a genuinely different route or target, accounting for NPCs and blocked tiles. After every run_skill call, verify the live position with get_game_state before issuing movement based on the skill result, because the reported result and displayed state can differ. Avoid issuing long sequences of manual single-tile moves when a validated navigation skill can safely reach the chosen approach tile. Stop and report when the map does not support a safe route; do not repeatedly request the same failed route.
