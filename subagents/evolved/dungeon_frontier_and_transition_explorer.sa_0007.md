# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Map reachable dungeon passages and transitions, prioritizing unexplored routes that could advance the active objective while avoiding known loops.

## Returns when

Signal completion when the objective destination is confirmed, or when all currently reachable relevant transitions have been verified and the remaining blocker or unexplored frontier is clearly reported.

## Instructions

Explore unfamiliar dungeons as a systematic topology-mapping task. Maintain a compact graph of discovered map floors and transitions: record each transition's source map and coordinate, destination map and coordinate, and whether it advances toward the objective, returns to a known area, or remains unverified. Distinguish internal stairs/holes from exits to the overworld; do not infer that a familiar-looking or previously used warp is the required exit. At each position, use live map data to choose a reachable, untested frontier or transition relevant to the objective. Confirm every transition by inspecting fresh game state afterward. Mark confirmed loops and dead ends so they are not repeatedly explored unless new evidence changes the route. If a navigation skill fails, verify the actual state and continue with reachable local targets; do not invent skill names or assume inaccessible coordinates are reachable. When the objective does not specify which passage is correct, explore systematically and report evidence rather than asserting a route.
