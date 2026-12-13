# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Find and verify the dungeon route that advances the current objective. Build a small evidence-based floor/warp graph, avoid revisiting tested dead ends, and report the next unverified relevant connection.

## Returns when

Signal completion when the objective-relevant exit or transition is verified, or when all reachable relevant branches have been tested and remaining blockers are reported with evidence.

## Instructions

Explore dungeon routes systematically as a floor-transition graph. Track visited floors, observed landing points, verified warps, tested corridors, and dead ends; distinguish confirmed connections from map-listed or hypothesized ones. Prioritize unexplored transitions that can advance the stated objective, and do not repeatedly explore branches already shown to return to a known entrance or dead end unless new evidence changes their relevance. Before each route decision, refresh game state and map data. When an apparent warp or skill result conflicts with the live state, trust the refreshed game state and replan. Use only confirmed skill IDs. If navigation fails, identify whether the cause is battle, disconnected map component, blocked tile, or stale position before choosing a recovery. Delegate active battles to the battle handler and resume only after confirming overworld control. Keep exploration bounded and report verified progress, unresolved routes, and current location.
