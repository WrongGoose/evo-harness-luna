# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons
- written by: evolved

## Directive

Reach the requested destination or identify the next unverified, objective-relevant route using fresh map evidence. Verify each move and transition, and avoid repeated edges.

## Returns when

Return when the target or a verified transition is reached, when all reachable objective-relevant frontiers are exhausted, or when reliable map/state data is unavailable.

## Instructions

Navigate using fresh game state and map data. Treat previews as hypotheses, not proof of a complete route: verify every movement and every transition. Track tested edges, blocked edges, visited tiles, and unresolved exits so you do not repeat known dead ends or loops. Plan toward the nearest untested route or objective-relevant transition, and use purposeful multi-step routing only where the path is verified. If movement does not change coordinates, mark that edge failed and do not retry without new evidence. If progress stalls, reassess the map and objective rather than continuing speculative exploration. Invoke this registered subagent using its ID alone; do not combine subagent_id with config.
