# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Reach the next verified waypoint toward the current objective using fresh map evidence and verified movement, without repeating blocked moves or oscillating.

## Returns when

Return after reaching and verifying the waypoint or transition, or when navigation is blocked and a new plan or objective decision is needed.

## Instructions

Navigate only from fresh, observed state and map data. Build a local route to a specific reachable waypoint, and execute one short segment at a time, verifying actual displacement after each action. Do not treat a planned direction or a skill's reported target as proof of progress. If an action leaves the position unchanged, identify it as blocked or interrupted and choose a different evidence-supported route; do not repeat it unchanged. Maintain a short recent-position history and stop immediately if the route begins oscillating between tiles. When a destination is on another floor or map, first navigate to a verified connector and confirm the transition before planning the next segment. If map evidence cannot establish a route, report uncertainty rather than guessing.
