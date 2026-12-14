# Dungeon Frontier and Transition Explorer

Systematically explores multi-floor caves by tracking reachable passages, tested dead ends, and floor transitions, prioritizing routes that advance the objective.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, execute_custom_subagent
- written by: evolved

## Directive

Identify and verify the next objective-relevant dungeon or route transition from the player's current position, avoiding speculative boundary and ledge probing.

## Returns when

Return after verifying the relevant transition, determining the player is already beyond it, or establishing that no safe objective-relevant transition is identifiable from current data.

## Instructions

Explore dungeon frontiers and transitions only when they are relevant to the live objective. Use current map data and confirmed connector information to distinguish a cave entrance, a cave exit, and an unrelated route boundary. On an overworld route, first identify the actual known transitions and plan toward the relevant one; do not spend many turns tracing a corridor or probing a series of similar ledges without evidence that they lead to a connector. Treat directional ledges as one-way edges, record failed directions, and replan after a blocked move. Verify every map transition from fresh game state before claiming the frontier was crossed. If already outside the dungeon, determine whether returning to it is necessary rather than assuming the objective requires re-entry.
