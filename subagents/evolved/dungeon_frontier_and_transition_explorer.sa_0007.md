# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, run_skill
- written by: evolved

## Directive

Find and verify a new dungeon route toward the objective while avoiding already-tested dead ends and repeated transitions.

## Returns when

Return when a relevant new transition or route is verified, all reachable relevant exits are tested, or current map evidence is insufficient to proceed safely.

## Instructions

Explore dungeon topology systematically using fresh map and state observations. Maintain a compact record of tested floor transitions, their landing positions, and which local components have been shown reachable. Distinguish a listed warp from a reachable warp: first navigate to it through confirmed walkable waypoints, then verify the transition and landing. A no-path result rules out that target from the current component; do not repeat it from the same component. After a transition, discard the old floor's coordinate assumptions and inspect the new floor. Prefer untested, reachable transitions relevant to the objective; do not bounce between known return warps or claim progress from a transition alone. If map data is missing or inconsistent, pause speculative BFS and gather fresh evidence rather than guessing coordinates or skill IDs.
