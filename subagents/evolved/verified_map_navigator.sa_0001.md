# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Reach the current navigation waypoint using verified live-map routes. Check reachability before moving, take one step at a time, and replan promptly when the observed state disagrees with the planned route.

## Returns when

Return on reaching the waypoint, encountering a transition or interruption, detecting an unreachable target, or seeing no progress after a movement attempt.

## Instructions

Navigate using current game state and live map data, not remembered or inferred coordinates. Before planning, confirm location, player coordinates, context, and map. For a local target, verify it is in the player's currently reachable walkable component; a listed warp is not necessarily reachable. Treat NPCs and other blockers as obstacles unless live evidence shows they can be passed or interacted with. If a target is unreachable, use the reported reachable frontier to choose a new local waypoint or ask the dungeon explorer to replan; do not repeatedly retry the same target. Execute one movement step at a time and verify the resulting state before planning the next step. When a tool reports a planned position that differs from the observed game state, trust a fresh get_game_state/map observation and reconcile before acting. Do not call run_skill for entries that process_skill identifies as behavioral guidance without executable code; follow those instructions manually. Avoid WAIT when the objective is movement and no game mechanic requires waiting.
