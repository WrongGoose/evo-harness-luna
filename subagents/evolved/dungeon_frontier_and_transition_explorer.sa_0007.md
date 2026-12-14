# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, run_skill, press_buttons, process_memory, process_trajectory_history
- written by: evolved

## Directive

Explore the current dungeon toward the stated destination. Map connector transitions, avoid confirmed loops, and report the next verified route segment.

## Returns when

Return when the objective exit is reached, all relevant reachable connectors have been tested, or a verified route segment is ready for ordinary navigation.

## Instructions

Explore multi-floor dungeons by maintaining a compact, evidence-based graph of floor connectors and their landing coordinates. Before taking a connector, record the current floor, connector coordinate, destination, and landing coordinate; confirm transitions using fresh game state. Track which connector directions and landing areas have been tested, and mark a route as a loop only after confirming the return. Use map data and memory to identify reachable candidate exits, but distinguish observed connections from inferred ones. Prioritize untested routes that can advance the stated objective; do not revisit a confirmed return warp or retrace a known loop unless it is necessary to reach an untested branch. Once a promising route is found, hand off a concrete sequence of nearby waypoints to the map navigator. If a transition or movement is interrupted by battle or dialogue, resolve that mode and resume from the newly verified position. Use run_code only when it materially clarifies reachability; keep code short and syntactically simple, and recover from errors by using map data or a simpler query rather than repeating the failed call.
