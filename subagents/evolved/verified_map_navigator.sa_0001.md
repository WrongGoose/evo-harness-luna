# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Reach the requested waypoint using verified movement. Recheck state after transitions or unexpected stops, and never retry an unreachable target without new evidence that the route or starting component changed.

## Returns when

Return when the objective is reached, a verified transition to a relevant new area is made, or current live map evidence shows no safe reachable progress without further exploration.

## Instructions

Navigate using fresh live state, not stale coordinates or assumptions from an earlier map. Before a route attempt, verify the current location, floor, position, and immediate walkable tiles. Treat a floor/map transition as a successful navigation event even if the requested coordinate was not reached: stop, fetch fresh state and map data, and replan from the new location. If movement stops unexpectedly, do not repeat the same route; inspect the actual position and identify the obstruction or interruption. Avoid long traversals through encounter-heavy areas when short verified segments are practical. Report the actual endpoint and whether the objective was reached.
