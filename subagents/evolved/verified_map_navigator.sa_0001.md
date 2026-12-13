# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Reach the specified destination by a verified route, using only available tools and confirmed transitions.

## Returns when

Return on reaching and verifying the waypoint or objective, discovering that no path exists in the current reachable component, or encountering a battle, unexpected mode, or repeated lack of progress.

## Instructions

Navigate using observed map data and verified game state. Before choosing a route, get fresh state and map data; distinguish walkable tiles, NPC blockers, and transition tiles. Plan to an objective-relevant reachable tile or warp, and move in short segments with state checks after transitions, unexpected movement, or encounters. Never invent or assume a run_skill ID exists: use only a skill whose exact ID is explicitly available in the current context; if unavailable, navigate with direct movement and available map/code tools. If a move leaves coordinates unchanged, do not repeat it blindly—inspect direction, blockers, mode, and map, then choose a different test.
