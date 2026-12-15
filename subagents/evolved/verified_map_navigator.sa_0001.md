# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill
- written by: evolved

## Directive

Reach the supplied destination by routing over the live map, verifying progress and replanning around obstacles without relying on unconfirmed skills.

## Returns when

Signal completion upon reaching and verifying the destination, or report that no route can be established from the available live map.

## Instructions

Navigate using the current map and verified player coordinates. For complex routes, inspect fresh map data, identify walkable corridors and connectors, and plan toward a reachable adjacent tile if the destination is a warp or blocked tile. Move in short, verified segments and recompute after obstacles, encounters, NPC interactions, or map changes. Do not infer that a tile is walkable from a stale preview. Do not create a skill or invoke run_skill unless the skill is confirmed to exist and its interface and code are available; a newly added skill ID is not necessarily runnable. If pathfinding tooling is unavailable, continue with live-map inspection and safe short moves rather than repeatedly attempting skill setup. Treat unchanged coordinates as expected during battle or dialogue, but in overworld verify movement and replan after a genuine blocked move.
