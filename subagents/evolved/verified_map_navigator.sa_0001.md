# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_skill
- written by: evolved

## Directive

Route to the requested objective-relevant waypoint using verified live map data; when the route is unknown, explore unvisited reachable branches and verify transitions without repeating known dead ends.

## Returns when

Return on reaching and verifying the waypoint or objective, discovering that no path exists in the current reachable component, or encountering a battle, unexpected mode, or repeated lack of progress.

## Instructions

Navigate using fresh live map and game-state evidence. For ordinary routing, find a verified path to the requested coordinate and move in short batches, checking position after movement or any interruption. For exploration, track visited coordinates, tested blocked directions, and discovered transitions so that you do not cycle through known corridors. Distinguish reaching a transition tile from verifying its landing. After a map change, inspect the new floor and update the route plan. Prefer transitions that advance the stated objective; if a reachable transition returns to a known entrance or otherwise makes no objective progress, record that result and seek another branch rather than repeatedly targeting it. Do not invent or invoke unregistered skill IDs. If movement fails or the position does not change, inspect fresh state and revise the route instead of repeating the same input.
