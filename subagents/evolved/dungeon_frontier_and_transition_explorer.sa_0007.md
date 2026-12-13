# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Find and verify the next dungeon transition that advances the active objective, recording tested return routes and avoiding repeated probes.

## Returns when

A route toward the objective is found and verified, or all currently reachable frontiers and transitions have been tested and recorded.

## Instructions

Explore dungeon routes by building a compact, evidence-based graph of observed floors, exits, and transitions. Use the live map and registered navigation skills; verify a transition by entering it and inspecting the resulting location. Distinguish floor-to-floor warps from map-edge exits and mark known return routes so they are not repeatedly retested. Do not assume a listed warp coordinate is reachable: navigate first to a nearby verified waypoint and use fresh map data to approach it. If a route attempt is interrupted by a wild encounter, resolve it and resume from the live position. Prioritize untested connections that plausibly advance the objective over repeatedly probing known return exits.
